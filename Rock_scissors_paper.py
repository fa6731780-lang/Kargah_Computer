import random

choices = ["rock", "paper", "scissors"]

print("1) Single player (vs computer)")
print("2) Two players")
mode = input("Game mode (1 or 2): ")

rounds = int(input("Number of rounds: "))

score1 = 0
score2 = 0
round_number = 1

while round_number <= rounds:
    print("\n--- Round", round_number, "of", rounds, "---")

    p1 = input("Player 1 (rock / paper / scissors): ")

    if mode == "1":
        p2 = random.choice(choices)
        print("Computer chose:", p2)
    else:
        p2 = input("Player 2 (rock / paper / scissors): ")

    if p1 not in choices or p2 not in choices:
        print("Invalid choice! This round will be repeated.")
        continue

    if p1 == p2:
        print("It's a tie!")
    elif (p1 == "rock" and p2 == "scissors") or (p1 == "scissors" and p2 == "paper") or (p1 == "paper" and p2 == "rock"):
        print("Player 1 wins!")
        score1 += 1
    else:
        print("Player 2 wins!")
        score2 += 1

    print("Score -> Player 1:", score1, "| Player 2:", score2)
    round_number += 1

print("\n=== Final Result ===")
print("Player 1:", score1)
print("Player 2:", score2)

if score1 > score2:
    print("🏆 Player 1 is the winner!")
elif score2 > score1:
    print("🏆 Player 2 is the winner!")
else:
    print("🤝 The game is a tie!")