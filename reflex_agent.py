import random
import os
import time

class GridEnvironment:
    def __init__(self, size=5):
        self.size = size
        self.agent_pos = [0, 0]
        self.goal_pos = [size - 1, size - 1]
        # Coordinates of obstacles
        self.obstacles = [(1, 0), (2, 2), (2, 3), (3, 1)]

    def get_percepts(self, direction):
        """Sense the state of the next cell in a given direction."""
        x, y = self.agent_pos
        
        if direction == "UP":    next_pos = [x - 1, y]
        elif direction == "DOWN":  next_pos = [x + 1, y]
        elif direction == "LEFT":  next_pos = [x, y - 1]
        elif direction == "RIGHT": next_pos = [x, y + 1]
        else: return "UNKNOWN"

        # Check for grid boundaries
        if not (0 <= next_pos[0] < self.size and 0 <= next_pos[1] < self.size):
            return "WALL"
        # Check for obstacles
        elif tuple(next_pos) in self.obstacles:
            return "OBSTACLE"
        # Check for Goal
        elif next_pos == self.goal_pos:
            return "GOAL"
        else:
            return "CLEAR"

    def move_agent(self, direction):
        """Actuator: Change the agent's position."""
        if direction == "UP":    self.agent_pos[0] -= 1
        elif direction == "DOWN":  self.agent_pos[0] += 1
        elif direction == "LEFT":  self.agent_pos[1] -= 1
        elif direction == "RIGHT":  self.agent_pos[1] += 1

    def display_grid(self):
        """Renders the grid environment visually in the terminal."""
        for row in range(self.size):
            grid_row = []
            for col in range(self.size):
                if [row, col] == self.agent_pos:
                    grid_row.append("🤖")  # Agent
                elif [row, col] == self.goal_pos:
                    grid_row.append("🏆")  # Goal
                elif (row, col) in self.obstacles:
                    grid_row.append("🧱")  # Obstacle/Wall
                else:
                    grid_row.append("▫️")  # Empty Cell
            print(" ".join(grid_row))
        print("-" * (self.size * 3))

class SimpleReflexAgent:
    def __init__(self, environment):
        self.env = environment
        
    def act(self):
        """Condition-Action Rules."""
        # Rule 1: Prioritize GOAL
        for direction in ["UP", "DOWN", "LEFT", "RIGHT"]:
            if self.env.get_percepts(direction) == "GOAL":
                self.env.move_agent(direction)
                return f"Moved {direction} to GOAL!"

        # Rule 2: Move CLEAR if possible
        available_directions = []
        for direction in ["UP", "DOWN", "LEFT", "RIGHT"]:
            if self.env.get_percepts(direction) == "CLEAR":
                available_directions.append(direction)

        if available_directions:
            chosen_dir = random.choice(available_directions)
            self.env.move_agent(chosen_dir)
            return f"Moved {chosen_dir}"
            
        # Rule 3: Trapped
        return "Trapped / No valid moves!"

# Simulation Execution
env = GridEnvironment()
agent = SimpleReflexAgent(env)

print("Starting simulation...\n")
steps = 0
max_steps =50

# Display initial state
print("Initial Grid Setup:")
env.display_grid()
time.sleep(5)

while steps < max_steps:
    steps += 1
    # Clear console for a fresh frame look (Optional)
    # os.system('cls' if os.name == 'nt' else 'clear') 
    
    action_taken = agent.act()
    print(f"Step {steps} | Action: {action_taken} | Position: {env.agent_pos}")
    env.display_grid()
    
    if env.agent_pos == env.goal_pos:
        print("🎉 Success: Goal reached!")
        break
        
    time.sleep(5) # Wait slightly before the next step to simulate animation

if steps == max_steps and env.agent_pos != env.goal_pos:
    print("❌ Simulation stopped: Maximum steps reached.")
