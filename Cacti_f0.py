def plant_cacti():
	change_hat(Hats.Cactus_Hat)
	n = 0
	gridSize = get_world_size() ** 2
	isFertilized = False
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if i <= get_world_size() and get_entity_type() != Entities.Cactus or get_entity_type() == None:
				harvest()
				if get_ground_type() == Grounds.Grassland:
					till()
					plant(Entities.Cactus)
					if isFertilized == True:
						use_item(Items.Fertilizer)
					
				elif get_ground_type() == Grounds.Soil:
					plant(Entities.Cactus)
					if isFertilized == True:
						use_item(Items.Fertilizer)
			elif i <= get_world_size() and get_entity_type() == Entities.Cactus:
				c_measure = measure()
				n_measure = measure(North)
				s_measure = measure(South)
				e_measure = measure(East)
				w_measure = measure(West)

				if n_measure != None and e_measure != None and w_measure != None and s_measure != None:
					if c_measure > n_measure:
						swap(North)
					if c_measure > e_measure:
						swap(East)
					if c_measure < w_measure:
						swap(West)
					if c_measure < s_measure:
						swap(South)
				
					if c_measure <= n_measure or c_measure <= e_measure:
						n += 1
				if n == gridSize - 1 and get_entity_type() == Entities.Cactus:
					harvest()
									
			move(North)
			if j == get_world_size() - 1:
				move(East)

def cactus_drone():
	d = []
	for i in range(max_drones()):
		drone = spawn_drone(plant_cacti)
		d.append(drone)
		move(East)
		move(East)