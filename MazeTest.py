directions = [North, East, South, West]
index = 0

def Solve_Maze():
	change_hat(Hats.Gold_Hat)
	global index
	reuse_maze = False
	mazeSize = get_world_size()
	mazeHalf = (get_world_size() / 2) - 1
	x, y = get_pos_x(), get_pos_y()
	
	if get_entity_type() != Entities.Hedge:
		#Move to center of field
		for i in range(mazeSize):
			if i <= mazeHalf:
				move(North)
				move(East)
				y += 1
				x += 1
				print("y = ", y)
				print("x = ", x)
				print("i = ", i)
			elif i > mazeHalf:
				break
			
				
	#Creates maze of mazeSize
	if get_entity_type() != Entities.Hedge and x == mazeHalf and y == mazeHalf:
		plant(Entities.Bush)
		substance = mazeSize * 2**(num_unlocked(Unlocks.Mazes) - 1)
		use_item(Items.Weird_Substance, substance)
		
	right_index = (index + 1) % 4
	left_index = (index - 1) % 4
	back_index = (index + 2) % 4

	#Moves through map and checks if can move and harvests
	#reuse maze
	if reuse_maze == False and get_entity_type() == Entities.Treasure:
		harvest()
	elif reuse_maze == True and get_entity_type() == Entities.Treasure:
		use_item(Items.Weird_Substance)
	#right
	if can_move(directions[right_index]):
		index = right_index
		move(directions[index])
	#forward
	elif can_move(directions[index]):
		move(directions[index])
	#left
	elif can_move(directions[left_index]):
		index = left_index
		move(directions[index])
	#back
	elif can_move(directions[back_index]):
		index = back_index
		move(directions[index])