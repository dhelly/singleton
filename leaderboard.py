class Leaderboard:

    def __init__(self):
        self.scores = {}

    def add_score(self, player, score):
        if player in self.scores:
            self.scores[player] += score
        else:
            self.scores[player] = score

    def get_leaderboard(self):
        return sorted(
            self.scores.items(),
            key=lambda x: x[1],
            reverse=True
        )

    def display(self):
        for player, score in self.get_leaderboard():
            print(f"{player}: {score}")

    def reset(self):
        self.scores.clear()

# Create a singleton instance of the Leaderboard class
leaderboard = Leaderboard()