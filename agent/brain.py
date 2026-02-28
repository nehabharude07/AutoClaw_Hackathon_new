# import openai
# import requests
# from config.settings import MODEL_PROVIDER, OPENAI_API_KEY, OLLAMA_MODEL

# class Brain:

#     def __init__(self):
#         if MODEL_PROVIDER == "openai":
#             openai.api_key = OPENAI_API_KEY

#     def think(self, prompt):

#         if MODEL_PROVIDER == "openai":
#             response = openai.ChatCompletion.create(
#                 model="gpt-4",
#                 messages=[{"role": "user", "content": prompt}]
#             )
#             return response["choices"][0]["message"]["content"]

#         elif MODEL_PROVIDER == "ollama":
#             response = requests.post(
#                 "http://localhost:11434/api/generate",
#                 json={
#                     "model": OLLAMA_MODEL,
#                     "prompt": prompt,
#                     "stream": False
#                 }
#             )
#             return response.json()["response"]



import requests
import openai
from config.settings import MODEL_PROVIDER, OPENAI_API_KEY, OLLAMA_MODEL


class Brain:

    def __init__(self):
        if MODEL_PROVIDER == "openai":
            openai.api_key = OPENAI_API_KEY

    # ---------------------------------
    # Core LLM Call
    # ---------------------------------
    def _call_openai(self, prompt, temperature):
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature
        )
        return response["choices"][0]["message"]["content"]

    def _call_ollama(self, prompt, temperature):
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": temperature
                }
            },
            timeout=120
        )

        if response.status_code == 200:
            return response.json().get("response", "").strip()
        else:
            return f"⚠️ Ollama Error: {response.text}"

    # ---------------------------------
    # Public Generate Function
    # ---------------------------------
    def generate(self, prompt, temperature=0.7):
        try:
            if MODEL_PROVIDER == "openai":
                return self._call_openai(prompt, temperature)

            elif MODEL_PROVIDER == "ollama":
                return self._call_ollama(prompt, temperature)

            else:
                return "⚠️ Invalid MODEL_PROVIDER configuration."

        except Exception as e:
            return f"❌ Model Error: {str(e)}"

    # ---------------------------------
    # Self Reflection Mode
    # ---------------------------------
    def generate_with_reflection(self, prompt):
        first_answer = self.generate(prompt)

        critique_prompt = f"""
You are an AI critic.
Analyze and improve the answer below.
Fix mistakes and improve clarity.

Question:
{prompt}

Original Answer:
{first_answer}

Improved Answer:
"""

        return self.generate(critique_prompt)

    # ---------------------------------
    # Smart Think Mode
    # ---------------------------------
    def think(self, prompt, reflect=True):
        if reflect:
            return self.generate_with_reflection(prompt)
        else:
            return self.generate(prompt)