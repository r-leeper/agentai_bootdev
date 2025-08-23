import os
from google.genai import types

def write_file(working_directory, file_path, content):
    # Validate paths
    full_path_abs = os.path.abspath(os.path.join(working_directory, file_path))
    abs_path_working = os.path.abspath(working_directory)

    if not full_path_abs.startswith(abs_path_working):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(full_path_abs):
        os.makedirs(os.path.dirname(full_path_abs), exist_ok=True)

    try:
        with open(full_path_abs, 'w') as f:
            f.write(content)
        return f'Successfully wrote content to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the provided content to the specified file within the working directory. Creates any necessary parent directories if they do not exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file where the content should be written, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content to write into the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)
