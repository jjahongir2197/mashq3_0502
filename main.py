class Team:
    def __init__(self, name):
        self.name = name
        self.played = 0
        self.wins = 0
        self.draws = 0
        self.losses = 0
        self.points = 0

    def result(self, scored, conceded):
        self.played += 1
        if scored > conceded:
            self.wins += 1
            self.points += 3
        elif scored == conceded:
            self.draws += 1
            self.points += 1
        else:
            self.losses += 1

    def info(self):
        return f"{self.name} | O‘yin: {self.played} | G: {self.wins} | D: {self.draws} | L: {self.losses} | Ball: {self.points}"


class League:
    def __init__(self):
        self.teams = []

    def add_team(self, t):
        self.teams.append(t)

    def show_table(self):
        sorted_teams = sorted(self.teams, key=lambda x: x.points, reverse=True)
        for t in sorted_teams:
            print(t.info())


league = League()
league.add_team(Team("Team A"))
league.add_team(Team("Team B"))

while True:
    print("\n1.Jamoa 2.O‘yin 3.Jadval 0.Exit")
    c = input(">>> ")

    if c == "1":
        league.add_team(Team(input("Jamoa nomi: ")))
    elif c == "2":
        i1 = int(input("Jamoa 1 index: "))
        i2 = int(input("Jamoa 2 index: "))
        s1 = int(input("Gol jamoa 1: "))
        s2 = int(input("Gol jamoa 2: "))
        league.teams[i1].result(s1, s2)
        league.teams[i2].result(s2, s1)
    elif c == "3":
        league.show_table()
    elif c == "0":
        break
