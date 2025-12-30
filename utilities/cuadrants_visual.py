def get_world_size():
	return 22

def get_cuadrants(grid_size):
	world_size = get_world_size()
	
	len_x = world_size // grid_size
	rest = world_size % grid_size
	
	
	cuadrants = []
	for y in range(len_x):
		cuadrant = []
		for x in range(len_x):
			c0 = (x*grid_size, y*grid_size)
			c1 = (c0[0] + grid_size , c0[1] + grid_size)
			cuadrant = [c0, c1]
			cuadrants.append(cuadrant)
		
		if rest!=0:
			last_x = grid_size * len_x
			c0 = (grid_size * len_x-1, y * grid_size-1)
			c1 = (c0[0] + rest, c0[1] + grid_size)
			cuadrant = [c0, c1]
			print(cuadrant)
			cuadrants.append(cuadrant)
	
	if rest!=0:
		last_x = grid_size * len_x
		c0 = (0, last_x)
		c1 = (c0[0] + world_size, c0[1]+rest)
		cuadrant = [c0, c1]
		print(cuadrant)
		cuadrants.append(cuadrant)
	return cuadrants
	
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

def visualize_dots(rectangles):
	max_x = max(max(rect[0][0], rect[1][0]) for rect in rectangles)
	max_y = max(max(rect[0][1], rect[1][1]) for rect in rectangles)

	# Create a 2D array to track which rectangle covers each cell (0 = empty)
	grid = np.zeros((max_y, max_x), dtype=int)

	# Mark all cells covered by rectangles with the rectangle index
	for rect_idx, rect in enumerate(rectangles, start=1):
		x1, y1 = rect[0]
		x2, y2 = rect[1]
		
		x_min, x_max = min(x1, x2), max(x1, x2)
		y_min, y_max = min(y1, y2), max(y1, y2)
		
		# Fill the cells in this rectangle with its index
		for y in range(y_min, y_max):
			for x in range(x_min, x_max):
				grid[y][x] = rect_idx

	# Create figure and axis
	fig, ax = plt.subplots(1, 1, figsize=(12, 12))

	# Generate colors for each rectangle
	colors = plt.cm.tab20(np.linspace(0, 1, len(rectangles)))

	# Draw each cell
	for y in range(max_y):
		for x in range(max_x):
			rect_idx = grid[y][x]
			if rect_idx > 0:
				# Draw filled cell with rectangle's color
				rectangle = patches.Rectangle((x, y), 1, 1, 
											  linewidth=0.5, 
											  edgecolor='black', 
											  facecolor=colors[rect_idx - 1],
											  alpha=0.7)
				ax.add_patch(rectangle)
			else:
				# Draw empty cell outline
				rectangle = patches.Rectangle((x, y), 1, 1, 
											  linewidth=0.5, 
											  edgecolor='gray', 
											  facecolor='white',
											  alpha=0.3)
				ax.add_patch(rectangle)

	# Set properties
	ax.set_aspect('equal')
	ax.set_xlim(0, max_x)
	ax.set_ylim(0, max_y)
	ax.set_xlabel('X (Column Index)', fontsize=12)
	ax.set_ylabel('Y (Row Index)', fontsize=12)
	ax.set_title('2D Array Visualization (1 unit = 1 cell)', fontsize=14, fontweight='bold')

	# Add grid lines at each cell boundary
	ax.set_xticks(range(0, max_x + 1))
	ax.set_yticks(range(0, max_y + 1))
	ax.grid(True, alpha=0.4, linewidth=0.5)

	# Invert y-axis if you want array[0][0] at top-left (like typical array indexing)
	# ax.invert_yaxis()

	plt.tight_layout()
	plt.show()

if __name__ == "__main__":
	visualize_dots(get_cuadrants(7))