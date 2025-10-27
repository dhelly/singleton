

class Leaderboard:
    _instance = None


    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # prevent reinitialization
        if not hasattr(self, 'initialized'):
            self.scores = {}
            self.initialized = True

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


if __name__ == "__main__":
    leaderboard = Leaderboard()
    leaderboard.add_score("Stephen", 10)
    leaderboard.add_score("Kate", 15)
    leaderboard.add_score("Stephen", 4)
    leaderboard.display()

    print("\nNow Dealing with 'another_leaderboard'")
    another_leaderboard = Leaderboard()
    another_leaderboard.add_score("Max", 7)
    another_leaderboard.add_score("Sarah", 13)    
    another_leaderboard.display()

    print("\nChecking if the two leaderboards are the same instance:")
    print(id(leaderboard), id(another_leaderboard))
    print(leaderboard is another_leaderboard)