import movements
import utils

def layer_movement(grid_size, layer):
	last_pos = (get_pos_x(), get_pos_y())	
	
	def get_layer_corner(layer):
		return layer, layer
	
	def get_layer_end(layer):
		if utils.is_even(layer):
			return (0,layer)
		else:
			return (layer,0)
	
	def is_going_to_corner(pos,corner,layer):
		if utils.is_even(layer):
			if corner[1] > pos[1]:
				return True
		else:
			if corner[0] > pos[0]:
				return True
		
		return False
		
	def move_closer_to_corner(layer):
		if utils.is_even(layer):
			move(North)
		else:
			move(East)
			
			
	def is_going_to_end(pos,end,layer):
		if utils.is_even(layer):
			if pos[0] > end[0]:
				return True
		else:
			if pos[1] > end[1]:
				return True
		
		return False
	
	def move_closer_to_end(layer):
		if utils.is_even(layer):
			move(West)
		else:
			move(South)
			

	layer_end = get_layer_end(layer)
	corner = get_layer_corner(layer)
		
	
	if last_pos == layer_end:
		if utils.is_even(layer):
			move(North)
		else:
			move(East)
		layer+=1
		return layer
	
	if is_going_to_corner(last_pos, corner, layer):
		move_closer_to_corner(layer)
		return layer
		
	if is_going_to_end(last_pos, layer_end,layer):
		move_closer_to_end(layer)
		return layer
		
			
	return layer
	
def execute():
	layer = 0
	while True:
		layer = layer_movement(get_world_size(),layer)
		
		


				
	
	
	
		
		
		
		

		
	