class Reflection:

    def analyze(self, result):
        if "error" in result.lower():
            return "Retry with correction"
        return "Task completed"