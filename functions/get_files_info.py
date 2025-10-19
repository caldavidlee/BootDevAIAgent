import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    wd_abs = os.path.abspath(working_directory)
    dir_abs = os.path.abspath(os.path.join(wd_abs, directory))

    if not (dir_abs == wd_abs or dir_abs.startswith(wd_abs + os.sep)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(dir_abs):
        return f'Error: "{directory}" is not a directory'

    if directory == ".":
        header = "Result for current directory:"
    else:
        header = f"Result for '{directory}' directory:"

    lines = []
    for name in os.listdir(dir_abs):
        path = os.path.join(dir_abs, name)
        size = os.path.getsize(path)
        is_dir = os.path.isdir(path)
        lines.append(f"- {name}: file_size={size} bytes, is_dir={is_dir}")

    return header + ("\n" + "\n".join(lines) if lines else "")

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


