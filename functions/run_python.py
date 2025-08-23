import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    # Validate paths
    full_path_abs = os.path.abspath(os.path.join(working_directory, file_path))
    abs_path_working = os.path.abspath(working_directory)

    if not full_path_abs.startswith(abs_path_working):
        return f'Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path_abs):
        return f'Error: File "{file_path}" not found.'

    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" not a Python file.'

    try:
        commands = ["python", full_path_abs]
        if args:
            commands.extend(args)

        completed_process = subprocess.run(
            commands,
            timeout=30,
            capture_output=True,
            text=True,
            cwd=working_directory)

        output = []

        if completed_process.stdout:
            output.append(f"STDOUT:\n{completed_process.stdout}")
        if completed_process.stderr:
            output.append(f"STDERR:\n{completed_process.stderr}")

        if completed_process.returncode != 0:
            output.append(f"Process exited with code {completed_process.returncode}")

        return "\n".join(output) if output else "No output produced."

    except Exception as e:
        return f"Error: executing Python file: {e}"

