import random

player_position = 0

while player_position < 100:
die_roll = random.randint(1, 6)
option = random.randint(0, 2)

if option == 1:
	player_position += die roll
elif option == 2:
	player_position -= die roll

if player_position < 0:
	player_position = 0
	
print(f“Player reached position: {player_position})
