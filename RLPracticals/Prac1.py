
import random

# Step 1: Create Grid World
grid_size = 6

start = (0, 0)
goal = (3, 3)
obstacle = (1, 1)

agent = start

# Step 2: Define Actions
actions = ["up", "down", "left", "right"]

# Step 3: Define Movement Function
def move(agent, action):

    row, col = agent

    if action == "up":
        row -= 1

    elif action == "down":
        row += 1

    elif action == "left":
        col -= 1

    elif action == "right":
        col += 1

    # Check grid boundaries
    row = max(0, min(row, grid_size - 1))
    col = max(0, min(col, grid_size - 1))

    new_position = (row, col)

    # Check obstacle
    if new_position == obstacle:
        print("Obstacle encountered!")
        return agent

    return new_position


# Step 4: Run Grid World Simulation
print("Starting Grid World Simulation")
print("Start Position:", start)
print("Goal Position:", goal)
print("Obstacle Position:", obstacle)

for step in range(20):

    # Select random action
    action = random.choice(actions)

    # Move agent
    agent = move(agent, action)

    print("\nStep:", step + 1)
    print("Action:", action)
    print("Agent Position:", agent)

    # Check goal
    if agent == goal:
        print("\nGoal Reached Successfully!")
        break

else:
    print("\nMaximum steps completed. Goal not reached!")


