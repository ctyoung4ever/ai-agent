import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt


def main():
    load_dotenv()

    # first define the api key(grabbing from the env file)
    api_key = os.environ.get("OPENROUTER_API_KEY")

    # raise value error that returns a missing statement
    if api_key is None:
        raise ValueError("Missing OPENROUTER_API_KEY")

    # define the parser variables that allow us to enter a prompt
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    
    # where we are sending out prompt to
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    # grabbing the response
    response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    temperature=0,
)

    # runtime error
    if response.usage is None:
        raise RuntimeError("Response did not include usage information")

    # print statements
    if args.verbose == True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()