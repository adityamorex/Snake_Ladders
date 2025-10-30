import random
import pandas as pd


def snake_and_laders():
#get user input

    while True:
        try:
            n = int(input("Enter the Grid Size n (Grid size will be nxn): "))
            if n <= 0:
                print("Invalid Grid Size, Grid Size must be greater than 0")
                continue
            break
        except ValueError:
            print("Invalid input. Enter a number")    

    highest_position = n * n
    print(f"Reach position {highest_position} to win the game")

    num_players = 4

#Setup player history and initialze players

    players = {
        f"Player {i + 1}": {
            "position": 0,
            "dice_history": [],
            "position_history": [], 
            "win_status": 0 }
    for i in range(num_players)}

#Game Loop

    winner = None
    print(f"\nWelcome to Digitial Snake and Ladders. The Board Size is {n} * {n} with the highest value being {highest_position}\n")

    while not winner:
        for name, data in players.items():
            #Dice History
            dice_roll = random.randint(1,6)
            data["dice_history"].append(dice_roll)

            #player movement -
            new_position = data["position"] + dice_roll
            
            if new_position > highest_position:
                new_position = data["position"]

            data["position"] = new_position
            data["position_history"].append(new_position)

            #check winner
            if new_position == highest_position:
                data["win_status"] = 1
                winner = name
                print(f"{name} wins the game !!")
                break

    #Output Data

    df = pd.DataFrame(
        {
            "Players": list(players.keys()),
            "Dice Roll History": [",".join(map(str, players[p]["dice_history"])) for p in players],
            "Position History": [",".join(map(str, players[p]["position_history"])) for p in players],
            "Win Status": [players [p] ["win_status"] for p in players]
        }
    )

    print("\nGame Summary:\n")
    print(df.to_string(index=False))

snake_and_laders()