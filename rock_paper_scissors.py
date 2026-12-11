import random

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

u_dict = {
            "Scissors": -1,
            "Rock": 0,
            "Paper": 1
}

c_dict = {
            -1: "Scissors",
            0: "Rock",
            1: "Paper"
}

def print_statistics(name, game_rounds, your_wins, your_losses, your_draws,
                     computer_wins, computer_losses, computer_draws,
                     your_score, com_score):
    print("\nFINAL RESULTS")
    print(f"Player: {name}")
    print(f"Total rounds played: {game_rounds}")
    print(f"Your Wins: {your_wins} | Your Losses: {your_losses} | Your Draws: {your_draws}")
    print(f"Computer Wins: {computer_wins} | Computer Losses: {computer_losses} | Computer Draws: {computer_draws}")
    print("\nFinal score:")
    print(f"{name}: {your_score}")
    print(f"Computer: {com_score}")


def get_name():
    while True:
        name = input("Enter your name: ").strip().capitalize()
        if name == "":
            print("It is ncessary. ")
        else:
            return name


def game():
    name = get_name()
    print(f"Hello {name}! Welcome to Rock, Paper, Scissors!")
    print("Choose the winning score:")
    print("1. First to 3 wins")
    print("2. First to 5 wins")
    print("3. First to 10 wins")

    while True:

        wining_scores = input("Enter your choice (1/2/3): ").strip()

        if wining_scores == "1":
            win_score = 3
            break
        elif wining_scores == "2":
            win_score = 5
            break
        elif wining_scores == "3":
            win_score = 10
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
            


    your_score  = 0
    com_score = 0
    game_rounds = 0
    your_wins = 0
    your_losses = 0
    your_draws = 0
    computer_wins = 0
    computer_losses = 0
    computer_draws = 0


        
    while True:
    
        user = input("Your turn: ").strip().capitalize()
        com = random.choice([-1, 0, 1])

        # Check if the user's input is valid
        if user not in u_dict:
            print("You entered an invalid choice!")
            print("Please choose Rock, Paper, or Scissors.")
            continue

        com_choice = c_dict[com]

        print(f"Your choice: {user}")
        print(f"Computer choice: {com_choice}")

        you = u_dict[user]
        result = you - com
                
        if result == 0:
            print("Draw")
            print(f"Your score remain same: {your_score}")
            print(f"Computer score remain same: {com_score}")
            your_draws += 1
            computer_draws += 1
        elif result in (-1, 2):
            print("You Lose")
            your_score += 0
            com_score += 1
            print(f"Your score is: {your_score}")
            print(f"Computer score is: {com_score}")
            your_losses += 1
            computer_wins += 1
        elif result in (1, -2):
            print("You Win")
            your_score += 1
            com_score += 0
            print(f"Your score is: {your_score}")
            print(f"Computer score is: {com_score}")
            your_wins += 1
            computer_losses += 1

        game_rounds += 1

        if your_score >= win_score or com_score >= win_score:
            print("\nGame Over!")
            if your_score > com_score:
                print("You are the winner.")
            elif your_score < com_score:
                print("Computer is winner.")
            else:
                print("Game is Draw!")
            print_statistics(
                name,
                game_rounds,
                your_wins,
                your_losses,
                your_draws,
                computer_wins,
                computer_losses,
                computer_draws,
                your_score,
                com_score,
            )
            break

   
greeting = "Welcome to Rock, Paper, Scissors!"
print(greeting)

while True:
    with open(BASE_DIR / "menu.txt", "r") as f:
        print(f.read())
    choice = input("Enter your choice (Play game/View rules/Exit): ").strip().lower()

    if choice == "play game":
        game()
    elif choice == "view rules":
        with open(BASE_DIR / "rules.txt", "r") as f:
            print(f.read())
    elif choice == "exit":
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice. Please enter Play game, View rules, or Exit.")
