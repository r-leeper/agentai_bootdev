import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
import config
from config import system_prompt


def main():
    load_dotenv()

    args = sys.argv[1:]

    if not args:
        print("AI Code Assistant")
        print('\n Usage: python main.py "<prompt>"')
        print('\n Example: python main.py "Tell me a joke"')
        sys.exit(1)

    if "--verbose" in args:
        args.remove("--verbose")
        verbose = True
    else:
        verbose = False

    user_prompt = " ".join(args)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    generate_content(client, messages, verbose)

def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )

    if verbose:
        print(f"User prompt: {messages[0].parts[0].text}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}\n")
        print(response.text)
    else:
        print(response.text)


if __name__ == "__main__":
    main()
