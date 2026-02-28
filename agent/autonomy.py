import time
from agent.brain import Brain
from agent.memory import Memory
from agent.planner import Planner
from agent.reflection import Reflection
from tools.terminal import run_command
from tools.file_tool import write_file
from tools.moltbook import post_update

class AutonomousAgent:

    def __init__(self):
        self.brain = Brain()
        self.memory = Memory()
        self.planner = Planner()
        self.reflection = Reflection()

    def run(self):

        while True:
            task = input("Enter task: ")

            context = self.memory.retrieve(task)
            prompt = f"Task: {task}\nContext: {context}"

            thought = self.brain.think(prompt)
            action = self.planner.decide(thought)

            if action == "terminal":
                result = run_command(task.replace("run ", ""))
            elif action == "write_file":
                result = write_file("output.txt", thought)
            elif action == "moltbook":
                result = post_update(thought)
            else:
                result = thought

            reflection = self.reflection.analyze(result)

            self.memory.store(task)
            self.memory.store(result)

            print("Result:", result)
            print("Reflection:", reflection)

            time.sleep(2)