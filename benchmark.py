import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def query_llm(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return response["choices"][0]["message"]["content"]

def generate_refactor_and_tests(code):
    prompt = f"""
You are a senior software engineer.
1. Refactor the following Python function.
2. Fix any bugs.
3. Generate pytest unit tests.

Return only valid Python code.

Function:
{code}
"""
    return query_llm(prompt)

if __name__ == "__main__":
    with open("sample_code.py", "r") as f:
        code = f.read()

    output = generate_refactor_and_tests(code)

    with open("generated_solution.py", "w") as f:
        f.write(output)

    print("Generated solution saved.")