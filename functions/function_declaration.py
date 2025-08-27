from google.genai import types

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
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content from the specified file_path, limited to the first 1000 bytes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to read contents from, relative to the working directory.",
            )
        },
    ),
)
schema_run_python = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the specified python file, passing along any optional args, constrained to the working directory. Returns the STDOUT and STDERR, as well as the exit code, if it is not 0. ",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the python file which is to be executed, relative to the working directory",
            ),
            "args": types.Schema(
              type= types.Type.STRING,
              description="The args to pass to the function. If none are provided, treat it as an empty array."
            )
        },
    ),
)
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Creates or overwrites the contents of the specified file with contents, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to be writen to, relative to the working directory",
            ),
            "content": types.Schema(
              type= types.Type.STRING,
              description="The content to be written into the file."
            )
        },
    ),
)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python, 
        schema_write_file
    ]
)