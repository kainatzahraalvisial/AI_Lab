import heapq
import time

# --- Define initial and goal states ---
# Each tuple represents a stack (bottom -> top)
start = (('A', 'C'), ('B',), ())
goal  = (('C', 'B', 'A'), (), ())

# --- Heuristic function ---
def h(state, goal):
    goal_pos = {}
    for si, stack in enumerate(goal):
        for h_idx, block in enumerate(stack):
            goal_pos[block] = (si, h_idx)
    mism = 0
    for si, stack in enumerate(state):
        for h_idx, block in enumerate(stack):
            if block not in goal_pos or goal_pos[block] != (si, h_idx):
                mism += 1
    return mism

# --- Generate neighbors (possible next moves) ---
def neighbors(state):
    n = len(state)
    next_states = []
    for i in range(n):
        if len(state[i]) == 0:
            continue
        for j in range(n):
            if i == j:
                continue
            new_state = [list(s) for s in state]
            block = new_state[i].pop()
            new_state[j].append(block)
            next_states.append(tuple(tuple(s) for s in new_state))
    return next_states

# --- A* Search Algorithm ---
def a_star(start, goal):
    open_heap = []
    heapq.heappush(open_heap, (h(start, goal), 0, start, [start]))
    closed = set()

    while open_heap:
        f, g, current, path = heapq.heappop(open_heap)
        if current in closed:
            continue
        closed.add(current)

        if current == goal:
            return path

        for nb in neighbors(current):
            if nb in closed:
                continue
            g2 = g + 1
            f2 = g2 + h(nb, goal)
            heapq.heappush(open_heap, (f2, g2, nb, path + [nb]))
    return None

# --- Pretty print a state as stacks ---
def print_state(state):
    max_height = max(len(stack) for stack in state)
    for level in range(max_height-1, -1, -1):
        row = ""
        for stack in state:
            if len(stack) > level:
                row += f"  {stack[level]}  "
            else:
                row += "     "
        print(row)
    print("-----" * len(state))
    print(" T1   T2   T3 ")
    print()

# --- Run A* and visualize each step ---
path = a_star(start, goal)

if path:
    print(f"\n Found path of length {len(path)-1} moves.\n")
    for step_idx, st in enumerate(path):
        print(f"Step {step_idx}:")
        print_state(st)
        time.sleep(0.7)  # optional: slows output so it's easier to follow
else:
    print("No path found.")
