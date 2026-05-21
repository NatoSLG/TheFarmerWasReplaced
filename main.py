import Trees_f0
import Pumpkin_f0
import Plant_f0
import Cacti_f0
import Maze_f0
import MazeTest

farm_Type = 5
#farm size 32x32 = 1024
while True:
	while num_drones() < max_drones():
		if farm_Type == 1 and spawn_drone(Trees_f0.plant_trees): #tree farm
			move(East)
			if can_harvest() != True:
				move(North)
		elif farm_Type == 2: #pumpkin farm
			Pumpkin_f0.pumpkin_drone()
		elif farm_Type == 3 and spawn_drone(Plant_f0.plant_entities): #full field farm
			move(East)
			if can_harvest() != True:
				move(North)
		elif farm_Type == 4: #cactus farm
			Cacti_f0.cactus_drone()
		elif farm_Type == 5:
			Maze_f0.Solve_Maze()
		elif farm_Type == 6:
			MazeTest2.spawn_maze_drones()