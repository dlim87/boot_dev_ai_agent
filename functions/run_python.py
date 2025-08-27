import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
  abs_working_dir = os.path.abspath(working_directory)
  target_dir = os.path.abspath(os.path.join(working_directory, file_path))
  if not target_dir.startswith(abs_working_dir):
    return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
  if not os.path.exists(target_dir):
    return f'Error: File "{file_path}" not found.'
  if (not os.path.isfile(target_dir)) or not target_dir.endswith('.py'):
    return f'Error: "{file_path}" is not a Python file.'
  
  try:
    print(f"Running {file_path} with args: {args}")
    output = subprocess.run(["python3", target_dir] + args, timeout = 30)
    if not output:
      return "No output produced"
    stdout = output.stdout
    stderr = output.stderr
    returncode = output.returncode

    result = f"STDOUT: {stdout}\nSTDERR: {stderr}"
    if returncode != 0:
      result += f"\nProcess exited with code {returncode}"
    result += "\n"
    return result

  except Exception as e:
    return f"Error: executing Python file: {e}"