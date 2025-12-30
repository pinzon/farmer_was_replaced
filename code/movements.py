import utils

def set_x(x):
	while get_pos_x() != x:
		move(East)


def set_y(y):
	while get_pos_y() != y:
		if get_pos_y() > y:
			move(South)
		else:
			move(North)

def set_x_y(x,y):
	set_x(x)
	set_y(y)
		

def move_inside_quadrant(c0, c2, last_pos):
	if last_pos == None:
		set_x_y(c0[0], c0[1])
		return c0
	
	if last_pos == (c2[0],c0[1]):
		return None
	
	x = last_pos[0]
	y = last_pos[1]
	if utils.is_even(x):
		if y < c2[1]:
			y+=1
			set_y(y)
			return (x,y)
			
		
		if y == c2[1]:
			if x < c2[0]:
				x += 1
				set_x(x)
				return (x,y)
			else:
				return None
	else:
		if y > c0[1]:
			y-=1
			set_y(y)
			return (x,y)
		elif y == c0[1]:
			if x < c2[0]:
				x += 1
				set_x(x)
				return (x,y)
			else:
				return None
			
			
def basic():
	if get_pos_y() == get_world_size() - 1:
			move(East)
	move(North)

def serpent(last_move):
	if last_move == None:
		move(North)
		return North
	x = get_pos_x()
	y = get_pos_y()
	limit = get_world_size() - 1 
	
	if last_move == North:
		if y < limit:
			move(North)
			return North
		if y == limit:
			move(East)
			return East

	if last_move == East:
		if y == limit:
			move(South)
			return South
		if y == 0:
			move(North)
			return North
			
	if last_move == South:
		if y > 0:
			move(South)
			return South
		if y == 0:
			move(East)
			return East
			
			
	
