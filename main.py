from game_services import game_services

if __name__ == "__main__":
    game_services.leaderboard.add_score("Stephen", 10)
    game_services.leaderboard.add_score("Kate", 15)
    game_services.leaderboard.add_score("Stephen", 4)
    game_services.leaderboard.display()

    print("\nNow Dealing with 'another_leaderboard'")
    game_services.leaderboard.add_score("Max", 7)
    game_services.leaderboard.add_score("Sarah", 13)    
    game_services.leaderboard.display()

