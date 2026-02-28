class Planner:

    def decide(self, thought):
        thought = thought.lower()

        if "run" in thought:
            return "terminal"
        elif "write file" in thought:
            return "write_file"
        elif "read file" in thought:
            return "read_file"
        elif "post" in thought:
            return "moltbook"
        else:
            return "none"