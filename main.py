from fastapi import FastAPI
import re
import math
import numpy as np
import sympy as sp
import datetime
from collections import deque
from sklearn.linear_model import LinearRegression
from agent.brain import Brain

# ==============================
# Initialize Brain + Memory
# ==============================
brain = Brain()
conversation_memory = deque(maxlen=5)

# ==============================
# Train Simple ML Model (Demo)
# y = 2x
# ==============================
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 6, 8, 10])

ml_model = LinearRegression()
ml_model.fit(X, y)

# ==============================
# Detect Math Expression
# ==============================
def is_math_expression(text):
    pattern = r'^[0-9+\-*/().^% pi e sqrt sin cos log ]+$'
    return re.match(pattern, text)

# ==============================
# Scientific Calculator (Safe)
# ==============================
def calculate_expression(expr):
    try:
        expr = expr.replace("^", "**")

        allowed_functions = {
            "__builtins__": None,
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "log": math.log,
            "pi": math.pi,
            "e": math.e
        }

        return eval(expr, allowed_functions)
    except:
        return None

# ==============================
# Symbolic Math Solver
# Example: x**2 - 4
# ==============================
def solve_symbolic(expr):
    try:
        x = sp.symbols('x')
        equation = sp.sympify(expr)
        solution = sp.solve(equation, x)
        return solution
    except:
        return None

# ==============================
# Statistics Engine
# Example: stats 1,2,3,4
# ==============================
def statistical_analysis(numbers):
    try:
        arr = np.array(numbers)
        return {
            "mean": float(np.mean(arr)),
            "median": float(np.median(arr)),
            "std_dev": float(np.std(arr)),
            "variance": float(np.var(arr))
        }
    except:
        return None

# ==============================
# ML Prediction Engine
# Example: predict 7
# ==============================
def ml_predict(value):
    try:
        prediction = ml_model.predict(np.array([[value]]))
        return float(prediction[0])
    except:
        return None

# ==============================
# MAIN LOOP
# ==============================
def run():
    print("🚀 Hybrid Autonomous AI Agent Started")
    print("Type 'exit' to quit\n")

    while True:
        task = input("Enter task: ").strip()

        if task.lower() in ["exit", "quit"]:
            print("Shutting down agent...")
            break

        # ======================
        # 1️⃣ Pure Math
        # ======================
        if is_math_expression(task):
            result = calculate_expression(task)
            if result is not None:
                print("Math Result:", result)
                continue

        # ======================
        # 2️⃣ Symbolic Equation
        # ======================
        if "x" in task:
            result = solve_symbolic(task)
            if result:
                print("Equation Solution:", result)
                continue

        # ======================
        # 3️⃣ Statistics Mode
        # ======================
        if task.startswith("stats"):
            try:
                nums = task.replace("stats", "").strip()
                numbers = list(map(float, nums.split(",")))
                result = statistical_analysis(numbers)
                print("Statistics:", result)
                continue
            except:
                print("Invalid stats format. Example: stats 1,2,3,4")

        # ======================
        # 4️⃣ ML Prediction Mode
        # ======================
        if task.startswith("predict"):
            try:
                value = float(task.replace("predict", "").strip())
                result = ml_predict(value)
                print("ML Prediction:", result)
                continue
            except:
                print("Invalid predict format. Example: predict 7")

        # ======================
        # 5️⃣ LLM Fallback
        # ======================
        conversation_memory.append(f"User: {task}")
        context = "\n".join(conversation_memory)

        smart_prompt = f"""
You are an advanced AI assistant.
Use reasoning and provide accurate answers.

Conversation History:
{context}

User Question:
{task}
"""

        response = brain.generate(smart_prompt)
        conversation_memory.append(f"AI: {response}")

        print("AI Response:", response)


if __name__ == "__main__":
    run()


# import re
# import math
# import numpy as np
# import sympy as sp
# import datetime
# from collections import deque
# from sklearn.linear_model import LinearRegression

# from agent.brain import Brain
# from backend.memory.vector_db import VectorDB

# # =====================================
# # Initialize Systems
# # =====================================
# brain = Brain()
# vector_memory = VectorDB()
# conversation_memory = deque(maxlen=5)

# # =====================================
# # ML Model (Initial)
# # =====================================
# X = np.array([[1], [2], [3], [4], [5]])
# y = np.array([2, 4, 6, 8, 10])

# ml_model = LinearRegression()
# ml_model.fit(X, y)

# # =====================================
# # Expression Fixer (85(5+2) → 85*(5+2))
# # =====================================
# def fix_expression(expr):
#     expr = re.sub(r'(\d)\(', r'\1*(', expr)
#     expr = re.sub(r'\)(\d)', r')*\1', expr)
#     return expr

# # =====================================
# # Safe Scientific Calculator
# # =====================================
# def calculate_expression(expr):
#     try:
#         expr = fix_expression(expr)
#         expr = expr.replace("^", "**")

#         allowed = {
#             "__builtins__": None,
#             "sqrt": math.sqrt,
#             "sin": math.sin,
#             "cos": math.cos,
#             "log": math.log,
#             "pi": math.pi,
#             "e": math.e,
#             "abs": abs,
#             "round": round
#         }

#         return eval(expr, allowed)
#     except:
#         return None

# # =====================================
# # Symbolic Math (Solve / Derivative / Integral)
# # =====================================
# def symbolic_engine(expr):
#     try:
#         x = sp.symbols('x')
#         expression = sp.sympify(expr)

#         if "diff" in expr:
#             return sp.diff(expression, x)

#         if "integrate" in expr:
#             return sp.integrate(expression, x)

#         return sp.solve(expression, x)
#     except:
#         return None

# # =====================================
# # Matrix Operations
# # Example: matrix [[1,2],[3,4]]
# # =====================================
# def matrix_operation(task):
#     try:
#         matrix_data = task.replace("matrix", "").strip()
#         matrix = np.array(eval(matrix_data))

#         return {
#             "matrix": matrix.tolist(),
#             "determinant": float(np.linalg.det(matrix)),
#             "inverse": np.linalg.inv(matrix).tolist() if np.linalg.det(matrix) != 0 else "Not Invertible"
#         }
#     except:
#         return None

# # =====================================
# # Statistics
# # Example: stats 1,2,3,4
# # =====================================
# def statistical_analysis(numbers):
#     arr = np.array(numbers)
#     return {
#         "mean": float(np.mean(arr)),
#         "median": float(np.median(arr)),
#         "std_dev": float(np.std(arr)),
#         "variance": float(np.var(arr))
#     }

# # =====================================
# # ML Prediction
# # =====================================
# def ml_predict(value):
#     return float(ml_model.predict(np.array([[value]]))[0])

# # =====================================
# # ML Retraining
# # Example: retrain 1,2,3,4 | 2,4,6,8
# # =====================================
# def retrain_model(task):
#     try:
#         data = task.replace("retrain", "").strip()
#         x_part, y_part = data.split("|")

#         X_new = np.array(list(map(float, x_part.split(",")))).reshape(-1, 1)
#         y_new = np.array(list(map(float, y_part.split(","))))

#         ml_model.fit(X_new, y_new)
#         return "Model retrained successfully."
#     except:
#         return "Invalid retrain format. Example: retrain 1,2,3 | 2,4,6"

# # =====================================
# # MAIN LOOP
# # =====================================
# def run():
#     print("🚀 Ultra Hybrid Autonomous AI Agent Started")
#     print("Type 'exit' to quit\n")

#     while True:
#         task = input("Enter task: ").strip()

#         if task.lower() in ["exit", "quit"]:
#             print("Shutting down agent...")
#             break

#         # 1️⃣ Math
#         math_result = calculate_expression(task)
#         if math_result is not None:
#             print("Math Result:", math_result)
#             continue

#         # 2️⃣ Symbolic / Derivative / Integral
#         if "x" in task or "diff" in task or "integrate" in task:
#             result = symbolic_engine(task)
#             if result:
#                 print("Symbolic Result:", result)
#                 continue

#         # 3️⃣ Matrix
#         if task.startswith("matrix"):
#             result = matrix_operation(task)
#             if result:
#                 print("Matrix Result:", result)
#                 continue

#         # 4️⃣ Stats
#         if task.startswith("stats"):
#             try:
#                 nums = task.replace("stats", "").strip()
#                 numbers = list(map(float, nums.split(",")))
#                 print("Statistics:", statistical_analysis(numbers))
#                 continue
#             except:
#                 print("Invalid stats format.")
#                 continue

#         # 5️⃣ ML Predict
#         if task.startswith("predict"):
#             value = float(task.replace("predict", "").strip())
#             print("ML Prediction:", ml_predict(value))
#             continue

#         # 6️⃣ Retrain ML
#         if task.startswith("retrain"):
#             print(retrain_model(task))
#             continue

#         # 7️⃣ Vector Memory Retrieval
#         related = vector_memory.search(task)
#         memory_context = "\n".join(related)

#         # 8️⃣ LLM Fallback
#         conversation_memory.append(f"User: {task}")
#         context = "\n".join(conversation_memory)

#         smart_prompt = f"""
# You are an advanced autonomous AI assistant.

# Relevant Memory:
# {memory_context}

# Conversation History:
# {context}

# User Question:
# {task}
# """

#         response = brain.generate(smart_prompt)

#         # Store in vector memory
#         vector_memory.add(f"User: {task}")
#         vector_memory.add(f"AI: {response}")

#         conversation_memory.append(f"AI: {response}")

#         print("AI Response:", response)


# if __name__ == "__main__":
#     run()