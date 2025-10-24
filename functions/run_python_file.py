import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        target = os.path.join(working_directory, file_path)
        absolute_path = os.path.abspath(working_directory)
        absolute_target = os.path.abspath(target)
        if absolute_path in absolute_target:
            if not os.path.exists(absolute_target):
                return f'Error: File "{file_path}" not found.'
            if (file_path[-3:] != ".py"):
                return f'Error: "{file_path}" is not a Python file.'
            
            try:

                args_command = ["python", absolute_target]
                if len(args) != 0:
                    args_command += args
                p = subprocess.run(args_command, capture_output=True, cwd=working_directory, timeout=30)

                return_code = ""
                if p.stdout.decode() == "" and p.stderr.decode() == "":
                    return_code = "No output produced"
                else:
                    return_code = f"STDOUT:{p.stdout.decode()}\nSTDERR:{p.stderr.decode()}"

                if p.returncode != 0:
                    return_code += f"\nProcess exited with code {p.returncode}"
                return return_code

            except Exception as f:
                return f"Error: executing Python file: {f}"



        else:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
          return f"Error: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)