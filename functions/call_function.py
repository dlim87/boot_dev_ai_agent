from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python import run_python_file
from functions.write_file import write_file

function_mapping = {
  "get_files_info": get_files_info,
  "get_file_content": get_file_content,
  "run_python_file": run_python_file,
  "write_file": write_file
}

def call_function(function_call_part, verbose=False):
  function = function_mapping[function_call_part.name]
  args = { "working_directory": "./calculator", **function_call_part.args}
  if verbose:
    print(f"Calling function: {function_call_part.name}({args})")
  else:
    print(f" - Calling function: {function_call_part.name}")

  if not function_call_part.name in function_mapping:
    return types.Content(
      role="tool",
      parts=[
          types.Part.from_function_response(
              name=function_call_part.name,
              response={"error": f"Unknown function: {function_call_part.name}"},
          )
      ],
    )

  result = function(**args)
  return types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
            name=function_call_part.name,
            response={"result": result},
        )
    ],
)