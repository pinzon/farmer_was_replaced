import utils

def action_wood():
	
	if can_harvest():
		harvest()
	
	if get_ground_type() != Grounds.Grassland:
		till()
	
	utils.water_soil()
		
	if utils.is_even(get_pos_x()):
		if utils.is_even(get_pos_y()):
			plant(Entities.Tree)
		else:
			plant(Entities.Bush)
	else:
		if utils.is_even(get_pos_y()):
			plant(Entities.Bush)
		else:
			plant(Entities.Tree)


def action_hay():
	
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Grassland:
		till()	
	utils.water_soil()
		
		
def action_carrot():
	
	if can_harvest():
		harvest()
	
	if get_ground_type() != Grounds.Soil:
		till()	
	
	utils.water_soil()
		
	plant(Entities.Carrot)
	
def action_pumpkin():
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()	
	plant(Entities.Pumpkin)
	
	utils.water_soil()

def action_sunflower():
	
	if can_harvest():
		harvest()
		
	if get_ground_type() != Grounds.Soil:
		till()	
	
	plant(Entities.Sunflower)
	
	utils.water_soil()

def action_cactus():
	
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()	
	plant(Entities.Cactus)
	
	utils.water_soil()