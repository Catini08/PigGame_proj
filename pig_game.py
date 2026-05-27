import random
import subprocess
import os

def clear():
    subprocess.run(
        ['cls' if os.name == 'nt' else 'clear']
    )

def roll():
    min_value = 1
    max_value = 6
    roll_res = random.randint(min_value, max_value)
    return roll_res


value = roll()

while True:
    clear()
    players = input("Enter the number of players (2 - 4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("must be between 2 - 4.")
    else: 
        print("must be a number.")

max_score = 20
player_scores = [0 for i in range(players)]

while max(player_scores) < max_score:
    for i in range(players):
        clear()

        for s in range(players): # checks for a winner
                if player_scores[s] >= max_score:
                    break


        scoreboard = "------------------------Scoreboard------------------------\n" #builds a scoreboard
        for n in range(players):
            scoreboard += f"Player {n + 1}: {player_scores[n]}  "
        scoreboard += "\n"

        print(scoreboard)
        roll_conf = input(f"\n  Player {i + 1} \n\n  wanna roll? (y): ")
        if roll_conf.lower() == "y":
            value = roll()
            player_scores[i] += value
            print(f"\nRolled {value}!")
            enter = input("Press [ENTER] to continue")

            scoreboard = "--------Scoreboard-------- \n"
            continue
        else:
            print("invalid input.")
            enter = input()
            continue

def winner(): #names a winner
    for k in range(players):
        if player_scores[k] >= max_score: 
            return f"Player {k + 1}"

clear()
print(f"{winner()} is the winner!")