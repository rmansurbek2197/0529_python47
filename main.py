class ScoreboardManager:
    def __init__(self):
        self.teams = {}
        self.games = []

    def add_team(self, name):
        self.teams[name] = 0

    def remove_team(self, name):
        if name in self.teams:
            del self.teams[name]

    def update_score(self, name, score):
        if name in self.teams:
            self.teams[name] = score

    def get_score(self, name):
        if name in self.teams:
            return self.teams[name]
        else:
            return None

    def add_game(self, team1, team2, score1, score2):
        self.games.append((team1, team2, score1, score2))

    def get_games(self):
        return self.games

    def get_team_scores(self):
        return self.teams

    def get_league_table(self):
        sorted_scores = sorted(self.teams.items(), key=lambda x: x[1], reverse=True)
        return sorted_scores

def print_scoreboard(scoreboard):
    print("Scoreboard:")
    for team, score in scoreboard.get_team_scores().items():
        print(f"{team}: {score}")

def print_league_table(scoreboard):
    print("League Table:")
    for team, score in scoreboard.get_league_table():
        print(f"{team}: {score}")

scoreboard = ScoreboardManager()
scoreboard.add_team("Team A")
scoreboard.add_team("Team B")
scoreboard.add_team("Team C")
scoreboard.update_score("Team A", 10)
scoreboard.update_score("Team B", 5)
scoreboard.update_score("Team C", 15)
scoreboard.add_game("Team A", "Team B", 3, 1)
scoreboard.add_game("Team B", "Team C", 2, 2)
scoreboard.add_game("Team A", "Team C", 1, 1)
print_scoreboard(scoreboard)
print_league_table(scoreboard)