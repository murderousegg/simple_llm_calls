import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        f_path = os.path.realpath(os.path.join(working_directory, file_path))
        working_directory = os.path.realpath(working_directory)

        if not (f_path == working_directory or f_path.startswith(working_directory + os.sep)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(f_path):
            return f'Error: File "{file_path}" not found.'
        
        if not f_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        completed_process = subprocess.run(["python", f_path, *args], cwd=working_directory,\
             timeout=30, capture_output=True, text=True)
        stdout=completed_process.stdout
        # if len(stdout) == 0:
        #     return f"No output produced"
            
        stderr=completed_process.stderr
        if completed_process.returncode!=0:
            exitcode = f" Process exited with code {completed_process.returncode}"
        else:
            exitcode = ""      
        return f"STDOUT: {stdout}, STDERR: {stderr}.{exitcode}"

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file at file_path relative to the working directory, given args.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file including file name relative to the working directory",
            ),
            "args":types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of args with which to run the python function in file_path. Keep empty if none specified"
            ),
        },
    ),
)