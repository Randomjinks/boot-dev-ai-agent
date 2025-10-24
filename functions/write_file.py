import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        target = os.path.join(working_directory, file_path)
        absolute_path = os.path.abspath(working_directory)
        absolute_target = os.path.abspath(target)
        if absolute_path in absolute_target:
            with open(absolute_target, "w") as f:
                f.write(content)
            if os.path.exists(absolute_target):
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
            else:
                return f"Error: Something went wrong and we couldn't write to {file_path}!"
        else:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
          return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)