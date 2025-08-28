import os
from dotenv import load_dotenv
from openai import OpenAI
import sys
import openai

load_dotenv()  # Load environment variables from .env file

client = OpenAI()

def chat_with_gpt(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # Lighter model
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=200  # Limit response length
        )
        return response.choices[0].message.content
    except openai.RateLimitError:  # Fixed namespace
        print("Sorry, I've hit my usage limit. Please try again later or check my quota.")
        sys.exit()
    except openai.OpenAIError as e:  # Fixed namespace
        return f"An error occurred: {str(e)}"

if __name__ == "__main__":
    print("ChatBot is ready! Type 'quit', 'bye', 'exit', or 'goodbye' to stop.")
    while True:
        user_input = input("You : ")
        if user_input.lower() in ["quit", "bye", "exit", "goodbye"]:
            print("See you again!")
            break
        response = chat_with_gpt(user_input)
        print("ChatBot : ", response)