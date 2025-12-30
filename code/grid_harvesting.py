import movements
import utils

import strategies




grass_strats = [
	 strategies.action_wood,
	strategies.action_hay,
]


soil_strats = [
	strategies.action_carrot,
 	strategies.action_pumpkin,
 	strategies.action_sunflower,
 	strategies.action_cactus
]

all_strats = grass_strats + soil_strats

def next_index(n, l):
	if n < len(l) - 1:
		return n+1
	else:
		return 0


def get_cuadrants(grid_size):
	world_size = get_world_size()
	
	len_x = world_size // grid_size
	rest = world_size % grid_size
	
	
	cuadrants = []
	for y in range(len_x):
		cuadrant = []
		for x in range(len_x):
			c0 = (x*grid_size, y*grid_size)
			c1 = (c0[0] + grid_size-1, c0[1] + grid_size-1)
			cuadrant = [c0, c1]
			cuadrants.append(cuadrant)
		
		if rest!=0:
			last_x = grid_size * len_x
			c0 = (grid_size * len_x, y * grid_size)
			c1 = (c0[0] + rest-1, c0[1] + grid_size-1)
			cuadrant = [c0, c1]
			cuadrants.append(cuadrant)
	
	if rest!=0:
		last_x = grid_size * len_x
		c0 = (0, last_x)
		c1 = (c0[0] + world_size-1, c0[1]+rest-1)
		cuadrant = [c0, c1]
		cuadrants.append(cuadrant)
	return cuadrants
	
def apply_strategy_on_cuadrant(strategy, cuadrant):
	c0 = cuadrant[0]
	c1 = cuadrant[1]
	last_pos =  movements.move_inside_quadrant(c0,c1, None)
	while last_pos != None:
		strategy()
		last_pos = movements.move_inside_quadrant(c0,c1, last_pos)
		
def random_index(limit):
	return random() * limit //1

def random_strat(strats):
	return strats[random_index(len(strats))]
	
def soil_based_strat(quadrant_n):
	if quadrant_n >= 0 and quadrant_n <= 3:
		return strategies.action_pumpkin
	elif quadrant_n >= 4 and quadrant_n <= 7:
		return strategies.action_wood
	elif quadrant_n >= 8 and quadrant_n <= 11:
		return random_strat([strategies.action_carrot,
 		strategies.action_sunflower,
 		strategies.action_cactus])
	return strategies.action_hay
		
		
def harvest_strategy():
		harvest()

def grid_strategy(target):
	last_cuadrant = 0
	size = 6
	cuadrants = get_cuadrants(size)
	last_strategy = 0
	only_harvest = False
	while not utils.all_are_done(target):
		strategy = soil_based_strat(last_cuadrant) 	
		apply_strategy_on_cuadrant(strategy, cuadrants[last_cuadrant])
		last_cuadrant = next_index(last_cuadrant, cuadrants)
		
		
		
		
		
		
	
	