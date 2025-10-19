import os
from google.genai import types

def write_file(working_directory, file_path, content):
    wd_abs = os.path.abspath(working_directory)
    dir_abs = os.path.abspath(os.path.join(wd_abs,file_path))
    if not (dir_abs == wd_abs or dir_abs.startswith(wd_abs+os.sep)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(dir_abs):
        try:
            os.makedirs(os.path.dirname(dir_abs), exist_ok = True)
        except Exception as e:
            return f'Error: creating dictionary: {e}'
    if os.path.exists(dir_abs) and os.path.isdir(dir_abs):
        return f'Error: "{file_path}" is a directory, not a file'
    try:
        with open(dir_abs, 'w') as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: writing to file: {e}'
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
    ),
)