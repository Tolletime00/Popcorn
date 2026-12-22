#!/usr/bin/env python3
"""Builds football/data/data.json for the Football app.

Schedule, lines and scores come from nflverse (games.csv), with ESPN's scoreboard laid over it for
live scores, final status and the latest spreads. The nflverse play-by-play, the data rbsdm.com is
built on, gives the numbers the app shows: EPA per play for offense and defense, over all plays,
dropbacks and rushes, counting only each team's last LAST_GAMES games of the regular season.
Two more sets are written to the file though the app does not show them: EPA per play over the whole
season, and a DVOA-style rating over the same last games (dvoa_calc.py; our own calculation built the
way FTN describes DVOA, not FTN's numbers). A copy of the app left open from before a switch keeps
its numbers, and going from one to another needs nothing rebuilt. ESPN's standings say which teams
are out of the playoff race; the app puts a line through their names. Team logos are fetched once
from ESPN.
"""
import csv, gzip, io, json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dvoa_calc
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data', 'data.json')
LOGOS = os.path.join(HERE, 'logos')
SEASON = int(os.environ.get('SEASON') or (datetime.now(timezone.utc).year if datetime.now(timezone.utc).month >= 3 else datetime.now(timezone.utc).year - 1))
LAST_GAMES = 8   # the numbers the app shows count each team's most recent games only: this many
GAMES_URL = 'https://github.com/nflverse/nflverse-data/releases/download/schedules/games.csv'
PBP_URL = f'https://github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_{SEASON}.csv.gz'
ESPN_URL = 'https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?week={week}&seasontype=2&dates={season}'
STANDINGS_URL = 'https://site.api.espn.com/apis/v2/sports/football/nfl/standings?season={season}'
PLAYOFF_TEAMS = 14   # of the 32: so no more than 18 can ever be out
LOGO_URL = 'https://a.espncdn.com/combiner/i?img=/i/teamlogos/nfl/500/{abbr}.png&w=120&h=120'
ESPN_TO_NFLVERSE = {'LAR': 'LA', 'WSH': 'WAS'}
# stadiums outside the US, by a word in their nflverse name, and the city the app shows
ABROAD = {'Tottenham': 'London', 'Wembley': 'London', 'Twickenham': 'London', 'Stade de France': 'Paris', 'Bernabeu': 'Madrid', 'Bernabéu': 'Madrid', 'Allianz': 'Munich', 'Bayern': 'Munich', 'Deutsche Bank': 'Frankfurt', 'Olympiastadion': 'Berlin', 'Olympic Stadium Berlin': 'Berlin', 'Azteca': 'Mexico City', 'Banorte': 'Mexico City', 'Maracana': 'Rio de Janeiro', 'Maracanã': 'Rio de Janeiro', 'Corinthians': 'São Paulo', 'Neo Qu': 'São Paulo', 'Croke': 'Dublin', 'Aviva': 'Dublin', 'Melbourne': 'Melbourne', 'Cricket Ground': 'Melbourne'}


def abroad_city(stadium):
    for word, city in ABROAD.items():
        if word.lower() in (stadium or '').lower():
            return city
    return None
NFLVERSE_TO_ESPN = {v: k for k, v in ESPN_TO_NFLVERSE.items()}
TEAMS = ['ARI', 'ATL', 'BAL', 'BUF', 'CAR', 'CHI', 'CIN', 'CLE', 'DAL', 'DEN', 'DET', 'GB', 'HOU', 'IND', 'JAX', 'KC', 'LA', 'LAC', 'LV', 'MIA', 'MIN', 'NE', 'NO', 'NYG', 'NYJ', 'PHI', 'PIT', 'SEA', 'SF', 'TB', 'TEN', 'WAS']
ET = ZoneInfo('America/New_York')


def fetch(url, timeout=120):
    req = urllib.request.Request(url, headers={'User-Agent': 'football-app-updater (github pages)'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def num(v):
    try:
        return float(v) if v not in (None, '', 'NA') else None
    except ValueError:
        return None


def schedule():
    """The season's regular-season games from nflverse, keyed by (week, away, home)."""
    text = fetch(GAMES_URL).decode('utf-8')
    games = {}
    for r in csv.DictReader(io.StringIO(text)):
        if r['season'] != str(SEASON) or r['game_type'] != 'REG':
            continue
        try:
            kick = datetime.strptime(f"{r['gameday']} {r['gametime'] or '13:00'}", '%Y-%m-%d %H:%M').replace(tzinfo=ET).astimezone(timezone.utc)
        except ValueError:
            kick = datetime.strptime(r['gameday'], '%Y-%m-%d').replace(hour=17, tzinfo=ET).astimezone(timezone.utc)
        away, home = r['away_team'], r['home_team']
        a, h = num(r['away_score']), num(r['home_score'])
        spread = num(r['spread_line'])   # positive: the home team is favored by that much
        rest = lambda v: int(float(v)) if v not in (None, '', 'NA') else None
        games[(int(r['week']), away, home)] = {
            'id': r['game_id'], 'week': int(r['week']), 'kickoff': kick.strftime('%Y-%m-%dT%H:%M:%SZ'),
            'away': away, 'home': home, 'awayScore': int(a) if a is not None else None, 'homeScore': int(h) if h is not None else None,
            'status': 'post' if a is not None and h is not None else 'pre', 'neutral': r['location'] == 'Neutral',
            'spread': spread,   # the away team's spread: +3 means the away team gets three points
            'awayRest': rest(r.get('away_rest')), 'homeRest': rest(r.get('home_rest')),   # days since each team last played (7 to start the season)
            'venue': r.get('stadium') or None, 'abroad': abroad_city(r.get('stadium')),
        }
    return games


def parse_details(details, away, home):
    """ESPN's 'CHI -3' into the away team's spread; None if it cannot be read."""
    if not details:
        return None
    d = details.strip().upper()
    if d in ('EVEN', 'PK', 'PICK', "PICK 'EM"):
        return 0.0
    parts = d.split()
    if len(parts) != 2:
        return None
    team = ESPN_TO_NFLVERSE.get(parts[0], parts[0])
    n = num(parts[1])
    if n is None:
        return None
    if team == away:
        return n
    if team == home:
        return -n
    return None


def espn_overlay(games):
    """Live scores, finals, kickoff times and the latest spreads from ESPN, where they match a game."""
    hits = 0
    for week in range(1, 19):
        try:
            d = json.loads(fetch(ESPN_URL.format(week=week, season=SEASON), timeout=40))
        except Exception as e:   # ESPN is a bonus; the nflverse data stands on its own
            print(f'espn week {week}: {e}', file=sys.stderr)
            continue
        for ev in d.get('events', []):
            try:
                comp = ev['competitions'][0]
                side = {c['homeAway']: c for c in comp['competitors']}
                away = ESPN_TO_NFLVERSE.get(side['away']['team']['abbreviation'], side['away']['team']['abbreviation'])
                home = ESPN_TO_NFLVERSE.get(side['home']['team']['abbreviation'], side['home']['team']['abbreviation'])
                g = games.get((week, away, home))
                if not g:
                    continue
                st = comp.get('status', {}).get('type', {})
                state = st.get('state')
                if state in ('pre', 'in', 'post'):
                    g['status'] = state
                if state in ('in', 'post'):
                    g['awayScore'] = int(side['away'].get('score') or 0)
                    g['homeScore'] = int(side['home'].get('score') or 0)
                if state == 'in':
                    g['detail'] = st.get('shortDetail') or st.get('detail') or ''
                if ev.get('date'):
                    g['kickoff'] = datetime.strptime(ev['date'], '%Y-%m-%dT%H:%MZ').strftime('%Y-%m-%dT%H:%M:%SZ')
                if comp.get('neutralSite') is not None:
                    g['neutral'] = bool(comp['neutralSite'])
                odds = comp.get('odds') or []
                if odds and state != 'post':
                    s = parse_details(odds[0].get('details'), away, home)
                    if s is not None:
                        g['spread'] = s
                hits += 1
            except Exception as e:
                print(f'espn event: {e}', file=sys.stderr)
    return hits


def read_eliminated(d):
    """The teams ESPN's standings mark as eliminated from playoff contention, under our abbreviations.

    Raises ValueError when the answer is not this season's 32 teams or cannot be right, so that a changed
    or mistaken answer is never taken to mean that nobody is out.
    """
    marks = {}
    for conf in d.get('children') or []:
        st = conf.get('standings') or {}
        if st.get('season') != SEASON:   # asked for a season it does not have, ESPN answers with the one it does
            raise ValueError(f"the standings are for {st.get('season')}, not {SEASON}")
        for e in st.get('entries') or []:
            ab = str((e.get('team') or {}).get('abbreviation'))
            mark = next((x for x in e.get('stats') or [] if x.get('name') == 'clincher'), None) or {}   # no mark at all: still in it, nothing clinched
            marks[ESPN_TO_NFLVERSE.get(ab, ab)] = str(mark.get('displayValue') or '').strip().lower() == 'e' or 'eliminated from playoff' in str(mark.get('description') or '').lower()
    if sorted(marks) != sorted(TEAMS):
        raise ValueError(f'the standings list {len(marks)} teams, not the {len(TEAMS)}')
    out = sorted(t for t, gone in marks.items() if gone)
    if len(out) > len(TEAMS) - PLAYOFF_TEAMS:
        raise ValueError(f'the standings mark {len(out)} teams as eliminated; no more than {len(TEAMS) - PLAYOFF_TEAMS} can be')
    return out


def eliminated(old):
    """The teams that can no longer reach the playoffs. If ESPN's standings cannot be read, the list from the last run stands: a team that is out stays out."""
    try:
        return read_eliminated(json.loads(fetch(STANDINGS_URL.format(season=SEASON), timeout=40)))
    except Exception as e:
        print(f'espn standings: {e}', file=sys.stderr)
        kept = old.get('eliminated') if isinstance(old, dict) and old.get('season') == SEASON else None
        return sorted(t for t in kept if t in TEAMS) if isinstance(kept, list) else []


def ratings():
    """From the play-by-play: EPA per play over each team's last LAST_GAMES games and over the season, the DVOA-style ratings over those last games, and the weeks they were in."""
    raw = gzip.decompress(fetch(PBP_URL, timeout=300)).decode('utf-8')
    blank = lambda: {'off': [[0.0, 0], [0.0, 0], [0.0, 0]], 'def': [[0.0, 0], [0.0, 0], [0.0, 0]]}   # a sum and a count for all plays, dropbacks and rushes
    acc = {t: blank() for t in TEAMS}   # the season
    by_week = {}                        # (team, week) -> the same sums for that one game
    through = 0
    plays = []
    for r in csv.DictReader(io.StringIO(raw)):
        if r.get('season_type') != 'REG':
            continue
        p = dvoa_calc.play_from_row(r)
        if p:
            plays.append(p)
        e = num(r.get('epa'))
        if e is None:
            continue
        is_pass, is_rush = r.get('pass') == '1', r.get('rush') == '1'
        if not (is_pass or is_rush):
            continue
        pos, de = r.get('posteam'), r.get('defteam')
        if pos not in acc or de not in acc:
            continue
        week = int(r.get('week') or 0)
        through = max(through, week)
        for side, team in (('off', pos), ('def', de)):
            for a in (acc[team][side], by_week.setdefault((team, week), blank())[side]):
                a[0][0] += e; a[0][1] += 1
                if is_pass: a[1][0] += e; a[1][1] += 1
                if is_rush: a[2][0] += e; a[2][1] += 1

    def per_play(s):
        out = {side: [round(x[0] / x[1], 3) if x[1] else None for x in s[side]] for side in ('off', 'def')}
        out['plays'] = s['off'][0][1]
        return out
    season = {t: per_play(s) for t, s in acc.items()}
    # each team's last games: a team plays once a week, so its weeks are its games, and a bye is a week it is not in
    epa_weeks = {t: sorted(w for (team, w) in by_week if team == t)[-LAST_GAMES:] for t in TEAMS}
    last = {}
    for t in TEAMS:
        s = blank()
        for w in epa_weeks[t]:
            for side in ('off', 'def'):
                for i in range(3):
                    s[side][i][0] += by_week[(t, w)][side][i][0]; s[side][i][1] += by_week[(t, w)][side][i][1]
        last[t] = per_play(s)
    through = max([through] + [p['week'] for p in plays])
    weeks = {t: sorted(w) for t, w in dvoa_calc.windows(plays, TEAMS, LAST_GAMES).items()}
    return {'epa': season, 'epaLast': last, 'epaWeeks': epa_weeks, 'through': through, 'dvoa': dvoa_calc.compute(plays, TEAMS, last=LAST_GAMES), 'dvoaWeeks': weeks}


def logos():
    os.makedirs(LOGOS, exist_ok=True)
    for t in TEAMS:
        path = os.path.join(LOGOS, f'{t}.png')
        if os.path.exists(path) and os.path.getsize(path) > 500:
            continue
        try:
            with open(path, 'wb') as f:
                f.write(fetch(LOGO_URL.format(abbr=NFLVERSE_TO_ESPN.get(t, t).lower()), timeout=40))
        except Exception as e:
            print(f'logo {t}: {e}', file=sys.stderr)


def previous():
    """The data file as the last run left it; None if there is none or it cannot be read."""
    try:
        with open(DATA, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None


def main():
    old = previous()
    games = schedule()
    print(f'{len(games)} games for {SEASON}')
    print(f'espn matched {espn_overlay(games)} games')
    r = ratings()
    print(f"through week {r['through']}: epa over the last {LAST_GAMES} games and the season, dvoa-style over the last {LAST_GAMES}")
    logos()
    body = {
        'app': 'Football', 'season': SEASON, 'throughWeek': r['through'],
        'games': sorted(games.values(), key=lambda g: (g['week'], g['kickoff'], g['away'])),
        'epaLast': r['epaLast'],     # EPA per play over each team's last LAST_GAMES games: what the app shows
        'epaGames': LAST_GAMES,
        'epaWeeks': r['epaWeeks'],   # the weeks those games were in, team by team
        'epa': r['epa'],             # EPA per play over the whole season; not shown
        'dvoa': r['dvoa'],           # the DVOA-style rating over each team's last LAST_GAMES games; not shown
        'dvoaGames': LAST_GAMES,
        'dvoaWeeks': r['dvoaWeeks'],
        'dvoaNote': f"DVOA-style: our own calculation from nflverse play-by-play, built the way FTN describes DVOA, over each team's last {LAST_GAMES} games. Not FTN's numbers.",
        'eliminated': eliminated(old),   # out of the playoff race, by ESPN's standings
    }
    print(f"{len(body['eliminated'])} teams out of the playoff race")
    if old and {k: v for k, v in old.items() if k != 'updated'} == body:
        print('no change')
        return
    body['updated'] = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(body, f, separators=(',', ':'), ensure_ascii=False)
    print(f'wrote {DATA} ({os.path.getsize(DATA)} bytes)')


if __name__ == '__main__':
    main()
