import random

class FourRoomEnvironment:
    def __init__(self):
        # Randomly set each of the 4 locations to Clean or Dirty
        self.rooms = {
            'A': random.choice(['Clean', 'Dirty']),
            'B': random.choice(['Clean', 'Dirty']),
            'C': random.choice(['Clean', 'Dirty']),
            'D': random.choice(['Clean', 'Dirty'])
        }
        # Start the vacuum in a random location
        self.vacuum_location = random.choice(['A', 'B', 'C', 'D'])
        self.path_cost = 0  # Initialize total path cost

    def is_all_clean(self):
        return all(status == 'Clean' for status in self.rooms.values())

class FourRoomReflexAgent:
    def __init__(self, move_cost=1, suck_cost=1):
        self.move_cost = move_cost
        self.suck_cost = suck_cost

    def perceive_and_act(self, env):
        loc = env.vacuum_location
        status = env.rooms[loc]

        print(f"Location: {loc} | Status: {status}")

        # Rule 1: If dirty, clean the room (+suck_cost)
        if status == 'Dirty':
            env.rooms[loc] = 'Clean'
            env.path_cost += self.suck_cost
            print(f" -> Action: SUCK (Cost +{self.suck_cost} | Total Cost: {env.path_cost})")
        
        # Rule 2: If clean, move clockwise A -> B -> D -> C -> A (+move_cost)
        elif loc == 'A':
            env.vacuum_location = 'B'
            env.path_cost += self.move_cost
            print(f" -> Action: MOVE RIGHT to B (Cost +{self.move_cost} | Total Cost: {env.path_cost})")
        elif loc == 'B':
            env.vacuum_location = 'D'
            env.path_cost += self.move_cost
            print(f" -> Action: MOVE DOWN to D (Cost +{self.move_cost} | Total Cost: {env.path_cost})")
        elif loc == 'D':
            env.vacuum_location = 'C'
            env.path_cost += self.move_cost
            print(f" -> Action: MOVE LEFT to C (Cost +{self.move_cost} | Total Cost: {env.path_cost})")
        elif loc == 'C':
            env.vacuum_location = 'A'
            env.path_cost += self.move_cost
            print(f" -> Action: MOVE UP to A (Cost +{self.move_cost} | Total Cost: {env.path_cost})")

# Run the simulation
env = FourRoomEnvironment()
# You can customize move_cost and suck_cost here (default is 1 for both)
agent = FourRoomReflexAgent(move_cost=1, suck_cost=1)

print("Initial Room States:", env.rooms)
print("Starting Location:", env.vacuum_location)
print("-" * 55)

steps = 0
while not env.is_all_clean():
    agent.perceive_and_act(env)
    steps += 1

print("-" * 55)
print(f"All 4 locations clean in {steps} steps!")
print(f"Total Path Cost: {env.path_cost}")
print("Final Room States:", env.rooms)
