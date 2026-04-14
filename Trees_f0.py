def plant_trees():
	change_hat(Hats.Tree_Hat)
	entities_list = [Entities.Grass, Entities.Carrot, Entities.Tree, Entities.Bush]
	x, y = get_pos_x(), get_pos_y()
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if i <= get_world_size() and can_harvest():
				#plants trees in a checkerd pattern
				if is_even(x) and is_even(y):
					harvest()
					plant(entities_list[2])
				elif is_even(x) == False and is_even(y) == False:
					harvest()
					plant(entities_list[2])
				#plant  in between
				elif is_even(x) and is_even(y) == False:
					harvest()
					if get_ground_type() == Grounds.Grassland:
						plant(entities_list[3])
					elif get_ground_type() ==  Grounds.Soil:
						plant(entities_list[1])
				elif is_even(x) == False and is_even(y):
					harvest()
					if get_ground_type() == Grounds.Grassland:
						plant(entities_list[3])
					elif get_ground_type() ==  Grounds.Soil:
						plant(entities_list[1])
				move(North)
				y += 1
			if j == get_world_size() - 1:
				move(East)
				x += 1
				
def is_even(n):
	return n % 2 == 0	