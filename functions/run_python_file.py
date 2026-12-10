import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)

        completed = subprocess.run(
            command,
            cwd=working_dir_abs,   # run from inside the working directory
            capture_output=True,   # collect stdout and stderr
            text=True,             # give us strings instead of bytes
            timeout=30,            # stop runaway scripts
        )

        output = []
        if completed.returncode != 0:
            output.append(f"Process exited with code {completed.returncode}")
        if not completed.stdout and not completed.stderr:
            output.append("No output produced")
        else:
            if completed.stdout:
                output.append(f"STDOUT:\n{completed.stdout}")
            if completed.stderr:
                output.append(f"STDERR:\n{completed.stderr}")

        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"
