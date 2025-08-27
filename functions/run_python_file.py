import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path):
    path = os.path.join(working_directory, file_path)
    if not os.path.abspath(path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute \"{file_path}\" as it is outside the permitted working directory'
    if not os.path.isfile(path):
        return f'Error: File \"{file_path}\" not found'
    if not path.endswith('.py'):
        return f'Error: {file_path} is not a Python file'
    try:
        result = subprocess.run(
            ['python3', file_path],
            capture_output=True,
            text=True,
            cwd=working_directory
        )

        output = []
        if result.stdout.strip():
            output.append(f'STDOUT: {result.stdout.strip()}')
        if result.stderr.strip():
            output.append(f'STDERR: {result.stderr.strip()}')
        if not output:
            output.append(f'No output produced by {file_path}')
        return '\n'.join(output)

    except subprocess.CalledProcessError as e:
        return f'Error executing {file_path}: {e}'
        

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file in the specified working directory. The file must be a valid Python script.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The working directory to use as the base for file paths.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file relative to the working directory.",
            ),
        },
    ),
)   