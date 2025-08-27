import os
from google.genai import types

def write_file(working_directory, file_path, content):
    path = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
   
    try:
        if not os.path.exists(path):
            dir_name = os.path.dirname(path)
            os.makedirs(dir_name, exist_ok=True)
    except Exception as e:
        return f'Error: Could not create directory for "{file_path}": {str(e)}'
    
    try:
        with open(path, 'w') as file:
            file.write(content)
    except Exception as e:
        return f'Error: Could not write to "{file_path}": {str(e)}'
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file in the working directory. If the file does not exist, it will be created. If the parent directory does not exist, it will be created as well.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The working directory to use as the base for file paths.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
    ),
)    
    