from openai import OpenAI
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
print("Loaded Key:", api_key)  # Debug line

client = OpenAI(api_key=api_key)

def generate_mcqs(topic, count=5):
    prompt = f"Generate {count} multiple-choice questions on '{topic}'. " \
             "Each question must be formatted as:\n" \
             "Q: <question>\nA) <option1>\nB) <option2>\nC) <option3>\nD) <option4>\nCorrect Answer: <letter>\n\n"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    mcqs = response.choices[0].message.content
    print("\nGenerated MCQs:\n", mcqs)

if __name__ == "__main__":
    topic = input("Enter topic for MCQ generation: ")
    count = int(input("How many MCQs to generate? "))
    generate_mcqs(topic, count)
