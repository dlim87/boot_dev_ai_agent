import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
  full_path = os.path.join(working_directory, file_path)
  if not os.path.isfile(full_path):
    return f'Error: File not found or is not a regular file: "{file_path}"'

  base_path = os.path.abspath(working_directory)
  abs_path = os.path.abspath(full_path)
  if not abs_path.startswith(base_path):
    return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
  
  with open(abs_path, "r") as f:
    file_content_string = f.read(MAX_CHARS)
    if os.path.getsize(abs_path) >= MAX_CHARS:
      file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
    return file_content_string