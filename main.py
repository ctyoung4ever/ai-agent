import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI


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
    args = parser.parse_args()

    # where we are sending out prompt to
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    # grabbing the response
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": args.user_prompt,
            }
        ],
    )

    # runtime error
    if response.usage is None:
        raise RuntimeError("Response did not include usage information")

    # print statements
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()