import os
from config import MAX_CHARACTERS
from google.genai import types

def get_file_content(working_directory, file_path):
    # Validate paths
    full_path_abs = os.path.abspath(os.path.join(working_directory, file_path))
    abs_path_working = os.path.abspath(working_directory)

    if not full_path_abs.startswith(abs_path_working):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path_abs):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        max_chars = MAX_CHARACTERS

        with open(full_path_abs, "r") as f:
            content = f.read()
            content_length = len(content)

        if content_length > max_chars:
            return content[:max_chars] + f'[... File {file_path} truncated to {max_chars} characters]'
        else:
            return content
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a specified file within the working directory. Automatically truncates the content if it exceeds the maximum allowed characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)
