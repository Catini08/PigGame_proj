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


value = 0

while True: # mandatory player number choice loop
    clear()
    players = input("Enter the number of players (2 - 4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Must be between 2 - 4.")
    else: 
        print("Must be a number.")

max_score = 20
player_scores = [0 for m in range(players)]
endgame = 0

while endgame == 0:
    for i in range(players):
        if max(player_scores) < max_score: # checks for winner mid match    
            while value != 1:
                clear()
                scoreboard = "------------------------Scoreboard------------------------\n" # defines a scoreboard
                for n in range(players):
                    scoreboard += f"Player {n + 1}: {player_scores[n]}  "
                scoreboard += "\n"

                print(scoreboard) # rolling prompt 
                roll_conf = input(f"\n  [Player {i + 1}] \n\n  Wanna roll? (Y): ")
                if roll_conf.lower() == "y":
                    value = roll()
                    player_scores[i] += value
                    print(f"\nRolled {value}!")
                    passing = False
                    enter = input("Press [ENTER] to continue")
                    if max(player_scores) >= max_score:
                        break
                        
                else:
                    def next_player(loop_place): # evaluates next player
                        if loop_place + 1 == players:
                            return 1
                        else:
                            return loop_place + 2

                    print(f"Ok. Player {next_player(i)}'s turn. [ENTER]")
                    passing = True
                    enter = input()
                    break

            if passing == True or max(player_scores) >= max_score:
                continue
            else:
                player_scores[i] = 0
                value = 0
                clear()
                print("Rolled a 1, turn done! [ENTER]")
                enter = input()
                continue

        else:
            def winner(): # finds a winner
                for k in range(players):
                    if player_scores[k] >= max_score: 
                        return f"Player {k + 1}"
            clear()
            print(f"{winner()} is the winner!")
            endgame = 1
            continue