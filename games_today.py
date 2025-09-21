import requests
from datetime import datetime
import pytz
import csv
from sports_data_objects import SPORTS as SPORTS

defaultDatapath = "data/database/"
games_today_folder = "data/games_today_files/"
sport_teams_folder = "data/sport_teams_files/"

def prompt_sport():
    print("Pick a sport:")
    for key, (name, _) in SPORTS.items():
        print(f" {key}) {name}")
    choice = input("Enter number: ").strip()
    return SPORTS.get(choice)

def fetch_games(sport_key):
    url = f"https://site.api.espn.com/apis/site/v2/sports/{sport_key}/scoreboard"
    resp = requests.get(url)
    if resp.status_code != 200:
        return []

    data = resp.json()
    est = pytz.timezone("US/Eastern")
    today = datetime.now(est).date()

    games = []
    for ev in data.get("events", []):
        comp = ev["competitions"][0]
        utc_time = datetime.fromisoformat(comp["date"].replace("Z", "+00:00"))
        est_time = utc_time.astimezone(est)

        # Only today's games
        if est_time.date() == today:
            teams = comp["competitors"]
            home = next(t for t in teams if t["homeAway"] == "home")
            away = next(t for t in teams if t["homeAway"] == "away")

            games.append({
                "date": est_time.strftime("%Y-%m-%d"),
                "time": est_time.strftime("%I:%M %p ET"),
                "home_team": home["team"]["displayName"],
                "home_abbr": home["team"]["abbreviation"],
                "away_team": away["team"]["displayName"],
                "away_abbr": away["team"]["abbreviation"],
            })
    return games

def save_games_csv(filename, games, sport_name):
    import os
    dir_path = os.path.dirname(filename)
    if dir_path and not os.path.exists(dir_path):
        os.makedirs(dir_path, exist_ok=True)
    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Sport", "Date", "Time", "Home Team", "Home Abbr", "Away Team", "Away Abbr"])
        for g in games:
            writer.writerow([
                sport_name,
                g["date"],
                g["time"],
                g["home_team"],
                g["home_abbr"],
                g["away_team"],
                g["away_abbr"],
            ])




def save_teams_to_csv(filename, teams):
    import os
    dir_path = os.path.dirname(filename)
    if dir_path and not os.path.exists(dir_path):
        os.makedirs(dir_path, exist_ok=True)
    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Team ID", "Name", "Abbreviation", "Location", "Sport"])
        for team in teams:
            writer.writerow([
                team["team_id"],
                team["name"],
                team["abbreviation"],
                team["location"],
                team["sport"],
            ])
           



import requests

def fetch_espn_teams(sport_key:str):
    sport = sport_key.split('/')[0]
    league = sport_key.split('/')[1]
    url = f"https://site.api.espn.com/apis/site/v2/sports/{sport}/{league}/teams"
    res = requests.get(url)

    if res.status_code != 200:
        raise Exception(f"Failed to fetch teams: {res.status_code}")

    data = res.json()
    teams = data.get("sports", [])[0].get("leagues", [])[0].get("teams", [])

    results = []
    for entry in teams:
        team_info = entry.get("team", {})
        abbreviation = team_info.get("abbreviation", "").lower()
        name = team_info.get("displayName", "")
        uid = f"{league}_{abbreviation}"

        results.append({
            "team_id": uid,
            "name": name,
            "abbreviation": abbreviation.upper(),
            "location": team_info.get("location", ""),
            "sport": league
        })

    return results

# Example usage:




def main():
    sport = prompt_sport()
    if not sport:
        print("Invalid choice.")
        return
    sport_name, sport_key = sport

    games = fetch_games(sport_key)
    teams = fetch_espn_teams(sport_key)

    if not teams:
        print("No teams found.")
    
    print(f"\nTeams in {sport_name}:")
    for team in teams:
        print(f" - {team['name']} ({team['abbreviation']})")

    if not games:
        print("No games today.")
        
    games_today_fn = games_today_folder + sport_name+"_games_today.csv"
    teams_fn = sport_teams_folder + sport_name+"_teams.csv"

    save_games_csv(games_today_fn, games, sport_name)
    save_teams_to_csv(teams_fn, teams)
    print(f"[+] Saved {len(games)} games to {games_today_fn}")
    print(f"[+] Saved {len(teams)} teams to {teams_fn}")

if __name__ == "__main__":
    main()
