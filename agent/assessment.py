def generate_assessment(topic):
    prompt = f"""
Create a 10 question assessment with answers on {topic}.
Include MCQs and descriptive.
"""
    return brain.generate(prompt)