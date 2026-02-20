import random

def play_turn(position):
die_roll = random.randint(1, 6)
option = random.randint(0, 2)

if option == 1:
if position + die_roll <= 100:
	position += die roll
elif option == 2:
	position -= die roll

if position < 0:
	position = 0

player1_position = 0
player2_position = 0

while player1_position < 100 and player2_position < 100:
	player1_position = play_turn(player1_position)
	if player1_position == 100:
		print(“Player 1 is the winner”)
		break

player2_position = play_turn(player2_position)
	if player2_position == 100:
		print(“Player 2 is the winner”)
		break
