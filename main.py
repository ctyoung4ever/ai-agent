import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

from config import MAX_ITERATIONS
from call_function import available_functions, call_function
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

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    # Keep calling the model until it gives a final answer (or we hit the limit)
    for _ in range(MAX_ITERATIONS):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
            temperature=0,
        )

        # runtime error
        if response.usage is None:
            raise RuntimeError("Response did not include usage information")

        if args.verbose:
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        # Add the assistant's turn (including any tool calls) to the conversation
        message = response.choices[0].message
        messages.append(message)

        # No tool calls means the model is done and this is its final answer
        if not message.tool_calls:
            print("Final response:")
            print(message.content)
            return

        # Run each requested tool and add its result to the conversation
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose=args.verbose)
            if not result_message.get("content"):
                raise RuntimeError(f"Function {tool_call.function.name} returned no content")
            if args.verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)

    print(f"Error: the agent did not produce a final response within {MAX_ITERATIONS} iterations")
    sys.exit(1)

if __name__ == "__main__":
    main()