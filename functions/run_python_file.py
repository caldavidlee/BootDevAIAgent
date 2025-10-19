import os
import subprocess
from google.genai import types

def run_python_file(working_directory,file_path, args=[]):
    wd_abs = os.path.abspath(working_directory)
    dir_abs = os.path.abspath(os.path.join(wd_abs,file_path))
    if not (dir_abs == wd_abs or dir_abs.startswith(wd_abs+os.sep)):
        return (
            f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        )
    if not os.path.exists(dir_abs):
        return (
            f'Error: File "{file_path}" not found.'
        )
    if not dir_abs.endswith('.py'):
        return (
            f'Error: "{file_path}" is not a Python file.'
        )
    cmd = ['python', dir_abs]
    cmd.extend(args or [])
    try: 
        result = subprocess.run(cmd, timeout=30, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True, cwd = wd_abs)
        output_parts = []
        if(result.stdout):
            output_parts.append(f'STDOUT: {result.stdout}')
        if(result.stderr):
            output_parts.append(f'STDERR: {result.stderr}')
        if(result.returncode != 0):
            output_parts.append(f'Process exited with code {result.returncode}')
        if(not output_parts):
            output_parts.append("No output produced.")
        return "\n".join(output_parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to run, relative to the working directory.",
            ),
        },
    ),
)