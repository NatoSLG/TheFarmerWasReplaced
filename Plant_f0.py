def plant_entities():
	change_hat(Hats.Wizard_Hat)
	entities_list = [Entities.Grass, Entities.Carrot, Entities.Bush]
	goal = num_items(Items.Wood)
				
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if i <= get_world_size() and can_harvest():
				harvest()
				#Plant carrots if more than 3M hay
				if num_items(Items.Hay) >= goal:
					if get_ground_type() == Grounds.Grassland:
						till()
						plant(entities_list[1])
					elif get_ground_type() ==  Grounds.Soil:
						plant(entities_list[1])
				#Start growing hay if less than 500k
				else:
					if get_ground_type() == Grounds.Soil:
						till()
						plant(entities_list[0])
					elif get_ground_type() ==  Grounds.Grassland:
						plant(entities_list[0])
						
				move(North)
			if j == get_world_size() - 1:
				move(East)