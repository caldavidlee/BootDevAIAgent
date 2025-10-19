import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    wd_abs = os.path.abspath(working_directory)
    dir_abs = os.path.abspath(os.path.join(wd_abs, file_path))

    if not (dir_abs == wd_abs or dir_abs.startswith(wd_abs + os.sep)):
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'    
    if not os.path.isfile(dir_abs):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(dir_abs, 'r') as file:
            file_content_string = file.read()
            if len(file_content_string) > MAX_CHARS:
                file_content_string = file_content_string[:MAX_CHARS] + '[...File:"{file_path}" truncated at 10000 characters]'
        return file_content_string
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to get the content of, relative to the working directory.",
            ),
        },
    ),
)