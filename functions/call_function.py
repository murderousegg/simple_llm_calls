import os
from google.genai import types
from functions.run_python_file import run_python_file
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file

def call_function(function_call_part, verbose=False):
    func_map = {"run_python_file": run_python_file,
        "get_file_content": get_file_content,
        "get_files_info":get_files_info,
        "write_file":write_file,
        }

    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    func = func_map.get(function_call_part.name)
    if func == None:
        return "Unknown function"
    
    kwarguments = dict(function_call_part.args)
    kwarguments["working_directory"]="./calculator"
    function_result = func(**kwarguments)
    if function_result.startswith("Error:"):
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": function_result},
            )
        ],
    )

