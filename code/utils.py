def is_even(n):
	return n % 2 == 0


def can_plant(something):
	cost = get_cost(something)
	for item in cost:
		amount_of_this_item_needed = cost[item]
		if num_items(item) < amount_of_this_item_needed: 
			return False
	return True

def all_are_done(target):
	enough_hay = num_items(Items.Hay) >= target 
	enough_wood = num_items(Items.Wood) >= target
	enough_carrots = num_items(Items.Carrot) >= target
	enough_pumpkins = num_items(Items.Pumpkin) >= target
	return enough_hay and enough_wood and enough_carrots and enough_pumpkins


def water_soil():
	return
	if get_water() < 5 and num_items(Items.Water) >= 1:
		use_item(Items.Water)
	
		
	