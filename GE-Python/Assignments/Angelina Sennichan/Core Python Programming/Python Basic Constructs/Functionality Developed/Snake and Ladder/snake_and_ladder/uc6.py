import random

player_position = 0
rolls_count = 0

while player_position < 100:
    die_roll = random.randint(1, 6)
    rolls_count += 1
    option = random.randint(0, 2)

if option == 1:
    if player_position + die_roll <= 100:
        player_position += die roll
    elif option == 2:
        player_position -= die roll

if player_position < 0:
	player_position = 0
	
print(f“Roll {rolls_count}: Position: {player_position}”)
print(f“Game won in {rolls_count} die rolls”)

