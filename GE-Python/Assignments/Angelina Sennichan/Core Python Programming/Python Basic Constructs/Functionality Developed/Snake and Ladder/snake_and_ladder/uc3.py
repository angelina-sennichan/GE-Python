import random 

player_position = 0 
die_roll = random.randint(1, 6) 
option = random.randint(0, 2) 

if option == 0: 
    print(“No play. Player stays at same position”) 
elif option == 1: 
    player_position += die roll 
    print(f“Ladder. Player moves ahead to: {player_position}”) 
else: 
    player_position -= die roll 
    print(f“Snake. Player moves behind to: {player_position}”) 