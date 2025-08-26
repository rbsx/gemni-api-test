import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
    intro = f"Result for current directory:" if directory == '.' else f"Result for '{directory}' directory:"
    print(intro)

    path = os.path.join(working_directory, directory)
    absp = os.path.abspath(path)
    if os.path.abspath(working_directory) not in absp:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(path):
        return f'Error: "{directory}" is not a directory'
    
    list = os.listdir(path)
    lines = []
    try:
        for e in list:
            fp = os.path.join(path, e)
            is_dir = os.path.isdir(fp)
            size = os.path.getsize(fp)
            lines.append(f"- {e}: file_size={size} bytes, is_dir={is_dir}")
        return '\n'.join(lines)
    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Read files in the specified directory along with their sizes, constrained to the working directory.",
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

