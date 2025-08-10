import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def get_winner(player, computer):
    if player == computer:
        return "tie"
    elif (player == "rock" and computer == "scissors") or \
         (player == "scissors" and computer == "paper") or \
         (player == "paper" and computer == "rock"):
        return "player"
    else:
        return "computer"

def main():
    print("===== Rock, Paper, Scissors Game =====")
    print("Type 'quit' to end the game.\n")

    player_score = 0
    computer_score = 0
    rounds = 0

    while True:
        player_choice = input("Choose rock, paper, or scissors: ").lower().strip()
        if player_choice == "quit":
            break
        if player_choice not in ["rock", "paper", "scissors"]:
            print("❌ Invalid choice! Please choose rock, paper, or scissors.\n")
            continue

        computer_choice = get_computer_choice()
        print(f"💻 Computer chose: {computer_choice}")

        winner = get_winner(player_choice, computer_choice)
        rounds += 1

        if winner == "tie":
            print("🤝 It's a tie!\n")
        elif winner == "player":
            print("✅ You win this round!\n")
            player_score += 1
        else:
            print("💻 Computer wins this round!\n")
            computer_score += 1

        print(f"Score → You: {player_score} | Computer: {computer_score}\n")

    print("\n===== Game Over =====")
    print(f"Total rounds played: {rounds}")
    print(f"Final Score → You: {player_score} | Computer: {computer_score}")

    if player_score > computer_score:
        print("🎉 You are the overall winner!")
    elif player_score < computer_score:
        print("💻 Computer wins overall!")
    else:
        print("🤝 It's an overall tie!")

if __name__ == "__main__":
    main()
