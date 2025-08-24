import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from prompts import system_prompt
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.get_files_info import schema_get_files_info
from functions.run_python import schema_run_python_file
from functions.call_function import call_function


available_functions_schemas = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)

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
        config=types.GenerateContentConfig(system_instruction=system_prompt,
                                           tools=[available_functions_schemas]),
    )

    if verbose:
        print(f"User prompt: {messages[0].parts[0].text}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}\n")
        if response.function_calls:
            for f_call in response.function_calls:
                f_call_result = call_function(f_call, verbose)
                if not f_call_result.parts[0]:
                    raise Exception("Error: Error in function call")
                print(f"-> {f_call_result.parts[0].function_response.response}")
        else:
            print(response.text)

    else:
        if response.function_calls:
            for f_call in response.function_calls:
                print(f"Calling function: {f_call.name}({f_call.args})")
        else:
            print(response.text)


if __name__ == "__main__":
    main()
