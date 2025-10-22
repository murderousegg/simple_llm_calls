import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file
from functions.call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files
So you can investigate bugged files, for instance within the calculator or pkg folder, that are responsible for the calculator.
All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt
)

def main():
    if len(sys.argv) > 1:
        prompt = sys.argv[1]
    else:
        print("No prompt provided")
        sys.exit(1)
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]
    for i in range(20):
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=config,
        )

        if not response.candidates:
            break

        parts = response.candidates[0].content.parts
        text = "".join(
            t for t in (
                (p.get("text") if isinstance(p, dict) else getattr(p, "text", None))
                for p in parts
            )
            if isinstance(t, str)
        )
        print(text)
        # if response.text:
        #     print(response.text)
        
        
        
        for candidate in response.candidates:
            messages.append(candidate.content)
        
        if response.function_calls:
            for function_call in response.function_calls:
                call_result = call_function(function_call, verbose=True)
                
                if call_result.parts[0].function_response.response:
                    messages.append(types.Content(role="user", parts=call_result.parts))
                    # print(f"-> {call_result.parts[0].function_response.response}")
        
        
        if len(sys.argv) > 2:
            if sys.argv[2] == "--verbose":
                print(f"User prompt: {prompt}")
                prompt_tokens = response.usage_metadata.prompt_token_count
                candidate_tokens = response.usage_metadata.candidates_token_count
                print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {candidate_tokens}")

if __name__ == "__main__":
    main()
