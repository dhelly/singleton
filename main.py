from leaderboard import leaderboard

if __name__ == "__main__":
    leaderboard.add_score("Stephen", 10)
    leaderboard.add_score("Kate", 15)
    leaderboard.add_score("Stephen", 4)
    leaderboard.display()

    print("\nNow Dealing with 'another_leaderboard'")
    from leaderboard import leaderboard
    
    leaderboard.add_score("Max", 7)
    leaderboard.add_score("Sarah", 13)    
    leaderboard.display()

