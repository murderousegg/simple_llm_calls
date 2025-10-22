import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    f_path = os.path.realpath(os.path.join(working_directory, directory))
    working_directory = os.path.realpath(working_directory)
    if not (f_path == working_directory or f_path.startswith(working_directory + os.sep)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.exists(f_path):
        return f'Error: "{directory}" is not a directory'
    f_list = os.listdir(f_path)
    f_str = ""
    for f in f_list:
        f_str += f"- {f}: file_size={os.path.getsize(os.path.join(f_path, f))} bytes, is_dir={not os.path.isfile(os.path.join(f_path,f))}\n"
        
    
    return f_str

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
