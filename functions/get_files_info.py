import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    # Validate paths
    full_path_abs = os.path.abspath(os.path.join(working_directory, directory))
    abs_path_working = os.path.abspath(working_directory)

    if not full_path_abs.startswith(abs_path_working):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(full_path_abs):
        return f'Error: "{directory}" is not a directory'

    try:
        dir_contents = os.listdir(full_path_abs)
        contents_info_list = []

        for i in dir_contents:
            contents_info_list.append(f" - {i}: file_size={os.path.getsize(os.path.join(full_path_abs, i))} bytes, "
                              f"is_dir={os.path.isdir(os.path.join(full_path_abs, i))}")
        contents_info = "\n".join(contents_info_list)
    except Exception as e:
        return f"Error: {e}"
    return contents_info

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