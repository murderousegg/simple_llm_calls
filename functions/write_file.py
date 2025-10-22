import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        f_path = os.path.realpath(os.path.join(working_directory, file_path))
        working_directory = os.path.realpath(working_directory)

        if not (f_path == working_directory or f_path.startswith(working_directory + os.sep)):
            return f'Error: Cannot list "{f_path}" as it is outside the permitted working directory'

        with open(f_path, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content into txt file specified at file_path relative to working_directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file including file name relative to the working directory. Must be .txt",
            ),
            "content":types.Schema(
                type=types.Type.STRING,
                description="String with the contents to be written to file in file_path."
            ),
        },
    ),
)