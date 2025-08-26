import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    path = os.path.join(working_directory, file_path)
    absp = os.path.abspath(path)

    if os.path.abspath(working_directory) not in absp:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(absp):
        return f'Error: File "{file_path}" not found.'
    
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        completed_process = subprocess.run(["python3", absp] + args, capture_output=True, text=True, cwd=working_directory, timeout=30)
        stdout = completed_process.stdout
        stderr = completed_process.stderr 
        returncode = completed_process.returncode

        if stderr:
            print(f"STDERR: {stderr}")
            if returncode > 0:
                print(f"Process exited with code {returncode}")
            return
        if stdout and len(stdout) < 1:
            return f"No output produced"
        return f"STDOUT: {stdout}"
    except Exception as e:
        return f"Error: executing Python file: {e}"
    



schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file on the specified path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of arguments for the function",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)
