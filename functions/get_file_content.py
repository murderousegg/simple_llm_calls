import os
from google.genai import types

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):

    try:
        ### file location
        f_path = os.path.realpath(os.path.join(working_directory, file_path))
        working_directory = os.path.realpath(working_directory)
        ### file checks
        if not (f_path == working_directory or f_path.startswith(working_directory + os.sep)):
            return f'Error: Cannot read "{f_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(f_path):
            return f'Error: File not found or is not a regular file: "{f_path}"'
        ### reading
        print(f_path)
        with open(f_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        if len(file_content_string) == MAX_CHARS:
            file_content_string += f"[...File '{file_path}' truncated at 10000 characters]"

        return file_content_string
    
    
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Extracts contents of specified file as a string. Maximum character limit of 10000 chars per file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file including file name relative to the working directory",
            ),
        },
    ),
)