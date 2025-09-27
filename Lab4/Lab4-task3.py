import numpy as np
import random
grid = np.array([
    ['.', 'C', 'F', 'C'],
    ['F', 'G', 'F', 'C'],
    ['C', 'F', 'C', 'G'],
    ['C', 'F', 'G', 'F']
])

pacman_pos = (0, 0)

powered = False

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
dir_names = ["up", "down", "left", "right"]

state_history = []

def update_state(grid):
    state_history.append(grid.copy())
    print(f"Updated state history length: {len(state_history)}")
    print("Latest state:")
    print(grid)
    return state_history

def simple_reflex_agent(pacman_pos, grid, powered):
    current = grid[pacman_pos]

    if current == 'F' or current == 'C':
        action = "EAT"
        print(f"Current: {current} -> Action: {action}")
        # Eat
        if current == 'C':
            powered = True
            print("Powered up!")
        grid[pacman_pos] = '.'
    elif current == 'G':
        if powered:
            action = "PASS"
            print("Powered: Pass through ghost")
        else:
            action = "DIE"
            print("Not powered: Died!")
            return action, pacman_pos, grid, powered
    else:
        possible_moves = []
        for i, (dx, dy) in enumerate(directions):
            nx, ny = pacman_pos[0] + dx, pacman_pos[1] + dy
            if 0 <= nx < 4 and 0 <= ny < 4:
                cell = grid[nx, ny]
                priority = 4  
                if cell == 'C':
                    priority = 0
                elif cell == 'F':
                    priority = 1
                elif cell == '.':
                    priority = 2
                elif cell == 'G' and powered:
                    priority = 3  
                else:
                    continue   
                possible_moves.append((priority, i, (nx, ny)))  
        if possible_moves:
            possible_moves.sort(key=lambda x: x[0])
            best_priority = possible_moves[0][0]
            best_moves = [m for m in possible_moves if m[0] == best_priority]
            chosen = random.choice(best_moves)
            best_dir = chosen[1]
            action = dir_names[best_dir]
            pacman_pos = chosen[2]
            print(f"Move: {action}")
        else:
            action = "NO_MOVE"
            print("No possible move!")

    update_state(grid)
    
    return action, pacman_pos, grid, powered

print("=== Simple Pacman Reflex Agent ===")
print("Initial Grid:")
print(grid)
print("Pacman at (0,0)")

max_steps = 50
step = 0

while True:
    step += 1
    print(f"\nStep {step}:")
    action, pacman_pos, grid, powered = simple_reflex_agent(pacman_pos, grid, powered)
    print("Grid now:")
    print(grid)
    print("Pacman at", pacman_pos)
    print("Powered:", powered)
    
    remaining = np.sum((grid == 'C') | (grid == 'F'))
    if remaining == 0 or action == "DIE" or step >= max_steps:
        break

initial_items = 12
remaining = np.sum((grid == 'C') | (grid == 'F'))
consumed = initial_items - remaining
score = consumed * 10 - step
print("\nFinal Grid:")
print(grid)
print("Consumed:", consumed, "/", initial_items)
print("Steps:", step)
print("Score:", score)
