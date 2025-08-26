import os
from google.genai import types

from config import MAX_CHARS_READ

def get_file_content(working_directory, file_path):
    path = os.path.join(working_directory, file_path)
    absp = os.path.abspath(path)

    if os.path.abspath(working_directory) not in absp:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(absp, "r") as file:
            content = file.read(MAX_CHARS_READ)
            size = os.path.getsize(absp)

            if size > MAX_CHARS_READ:
                content += '[...File "{file_path}" truncated at 10000 characters]'
            
            return content
    except Exception as e:
        return f"Error: {e}"



schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file's content on the given path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to read from, relative to the working directory"
            )
        }
    )
)