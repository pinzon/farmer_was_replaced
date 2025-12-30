import utils
import movements

target = 10000
product = Items.Carrot

def next_product(product):
	if product == Items.Hay:
		return Items.Wood
		
	if product == Items.Wood:
		return Items.Carrot

	if product == Items.Carrot:
		return Items.Pumpkin
	
	return Items.Hay
	
def all_are_done(target):
	enough_hay = num_items(Items.Hay) >= target 
	enough_wood = num_items(Items.Wood) >= target
	enough_carrots = num_items(Items.Carrot) >= target
	enough_pumpkins = num_items(Items.Pumpkin) >= target
	return enough_hay and enough_wood and enough_carrots and enough_pumpkins
	
def only_hay_strategy(target):
	clear()
	last_move = None
	while num_items(Items.Hay) < target:
		if can_harvest():
			harvest()
		
		last_move = movements.serpent(last_move)
def pos_is_even():
	x = get_pos_x()
	y = get_pos_y()
	
	return (x % 2 == 0) and (y % 2 == 0)

def only_wood_strategy(target):
	
	last_move = None
	while num_items(Items.Wood) < target:		
		if can_harvest():
			harvest()
			
			if pos_is_even():
				plant(Entities.Tree)
			else:	
				plant(Entities.Bush)
			
		
		last_move = movements.serpent(last_move)
		
def requirements_are_met(target):
	t = num_items(Items.Carrot) >= target
	return t
	

def only_pumpkin_strategy(target):
	last_move = None
	while num_items(Items.Pumpkin) < target and utils.can_plant(Entities.Pumpkin):
		if get_ground_type() != Grounds.Soil:
			till()
		if can_harvest():
			harvest()
		plant(Entities.Pumpkin)
		
		last_move = movements.serpent(last_move)


def only_carrot_strategy(target):
	
	
	last_move = None
	while num_items(Items.Carrot) < target and utils.can_plant(Entities.Carrot):
		if get_ground_type() != Grounds.Soil:
			till()
		if can_harvest():
			harvest()
		plant(Entities.Carrot)		
		last_move = movements.serpent(last_move)
		
	
def get_all(target):
	product = None
	while not all_are_done(target):
		clear()
		do_a_flip()
		product = next_product(product)
		if product == Items.Hay:
			only_hay_strategy(target)
			
		if product == Items.Wood:
			only_wood_strategy(target)
				
		if product == Items.Carrot:
			only_carrot_strategy(target)
	
		if product == Items.Pumpkin:
			only_pumpkin_strategy(target)
	print("done")