
world_state = {"A": "dirty", "B": "dirty"} 

current_location = "A"  
steps = 0

def update_state(location, action, world_state):
    
    if action == "SUCK":
        world_state[location] = "clean"  
    print(f"Updated world state: A = {world_state['A']}, B = {world_state['B']}")
    return world_state

def simple_reflex_agent(location, world_state):
    

    is_dirty = world_state[location] == "dirty"
    
    print(f"\nStep {steps + 1}: Location = {location}, Status = {world_state[location]}")
    
    if is_dirty:
        action = "SUCK"
    else:
      
        if location == "A":
            action = "RIGHT"  
        else:
            action = "LEFT"  
    
    print("Action:", action)
    
    world_state = update_state(location, action, world_state)
    
    if action == "RIGHT":
        location = "B"
    elif action == "LEFT":
        location = "A"
    
    return action, location, world_state

print("Start world: A = dirty, B = dirty")
print("Agent at A")

for i in range(4):
    steps += 1
    action, current_location, world_state = simple_reflex_agent(current_location, world_state)

clean_count = 0
if world_state["A"] == "clean":
    clean_count += 1
if world_state["B"] == "clean":
    clean_count += 1

score = clean_count * 10 - steps
print("\nFinal world: A =", world_state["A"], ", B =", world_state["B"])
print("Score:", score)
