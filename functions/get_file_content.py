import os
from google.genai import types

def get_file_content(working_directory, file_path):
    path = os.path.abspath(os.path.join(working_directory, file_path))
    if not path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(path):
        return f'Error: "{file_path}" is not a file'
    MAX_CONTENT_LENGTH = 10000
    try:
        with open(path, 'r') as f:
            content = f.read(MAX_CONTENT_LENGTH+1)
            
            if len(content) > MAX_CONTENT_LENGTH:
                return content[:MAX_CONTENT_LENGTH] + f"\n...File {file_path} truncated at 10000 characters"
            return content
    except Exception as e:
        return f"Error: {e}"    
    


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the content of a specified file, constrained to the working directory. If the file is larger than 10,000 characters, it will be truncated.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The working directory to use as the base for file paths.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file relative to the working directory. If not provided, defaults to the working directory itself."    
            ),
        },
    ), 
)