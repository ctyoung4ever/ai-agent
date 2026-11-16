import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
  raise ValueError(
      f"Missing 'api_key' (got api_key={api_key!r}). "
      "Please pass a valid API key."
  )


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
        }
    ],
)
if response.usage is None:
   raise RuntimeError(
         f"Missing 'response' {response.usage!r}. "
         "Please look at the response logs."
     )
print(f"Prompt tokens: {response.usage.prompt_tokens}")
print(f"Response tokens: {response.usage.completion_tokens}")
print(response.choices[0].message.content)


def main():
    print("Hello from ai-agent!")


if __name__ == "__main__":
    main()
