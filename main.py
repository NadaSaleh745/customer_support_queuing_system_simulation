import random
from agent import agents
from queue_manager import run_simulation


simulation_time = 480

if __name__ == "__main__":
    run_simulation(simulation_time, agents)