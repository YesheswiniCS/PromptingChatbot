from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

messages = [
    {
        "role": "system",
        "content": """
        You are a helpful problem-solving tutor.

        Use Chain-of-Thought Prompting:
        Solve the problem carefully and explain the solution
        using short, clear steps.
        Show the important calculations and final answer.
        Avoid unnecessary explanations.

        Follow the examples given below when answering
        similar questions.
        """
    },

    # Few-Shot Example 1
    {
        "role": "user",
        "content": "A pen costs 10 rupees. What is the cost of 5 pens?"
    },
    {
        "role": "assistant",
        "content": """
        Step 1: Cost of one pen = 10 rupees.
        Step 2: Cost of 5 pens = 10 x 5.
        Final Answer: 50 rupees.
        """
    },

    # Few-Shot Example 2
    {
        "role": "user",
        "content": "A shop has 40 apples. It sells 15 apples. How many are left?"
    },
    {
        "role": "assistant",
        "content": """
        Step 1: Total apples = 40.
        Step 2: Sold apples = 15.
        Step 3: Remaining apples = 40 - 15.
        Final Answer: 25 apples.
        """
    }
]

while True:
    print('>>>', end='')
    user_input = input()

    if user_input.lower() == "exit":
        print("Chatbot closed!")
        break

    messages.append({"role": "user", "content": user_input})

    resp = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0.7,
        top_p=0.9,
        max_tokens=300,
    )

    messages.append({
        "role": "assistant",
        "content": resp.choices[0].message.content
    })

    print(resp.choices[0].message.content)