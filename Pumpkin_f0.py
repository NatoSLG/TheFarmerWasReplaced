def plant_pumpkin():
	change_hat(Hats.Pumpkin_Hat)
	n = 0
	gridSize = get_world_size() ** 2
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if i <= get_world_size():
				if can_harvest() and get_entity_type() == Entities.Dead_Pumpkin:
					harvest()
				elif get_entity_type() == Entities.Pumpkin:
					n += 1
					quick_print(n)
				if n == gridSize and get_entity_type() == Entities.Pumpkin:
					harvest()
					
				if get_ground_type() == Grounds.Grassland:
						till()
						plant(Entities.Pumpkin)
				elif get_ground_type() == Grounds.Soil:
						plant(Entities.Pumpkin)
			move(North)
			if j == get_world_size() - 1:
				move(East)

def pumpkin_drone():
	d = []
	for i in range(max_drones()):
		drone = spawn_drone(plant_pumpkin)
		d.append(drone)
		move(East)
		move(East)
		move(East)
		move(East)
		move(East)	
	