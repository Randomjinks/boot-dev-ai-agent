import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        message = []
        target = os.path.join(working_directory, directory)
        absolute_path = os.path.abspath(working_directory)
        absolute_target = os.path.abspath(target)
        if not os.path.isdir(absolute_target):
            return f'Error: "{directory}" is not a directory'
        if absolute_path in absolute_target:
            contents = (os.listdir(absolute_target))
            for content in contents:
                abs_content = os.path.join(absolute_target, content)
                message.append(f"- {content}: file_size={os.path.getsize(abs_content)} bytes, is_dir={os.path.isdir(abs_content)}")
        else:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        return "\n".join(message)
    except Exception as e:
        return f"Error: {e}"
    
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