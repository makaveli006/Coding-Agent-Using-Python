import os
import subprocess
import time

def run_python_file(working_directory: str, file_path: str):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{file_path}" is not in the working dir'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" is not a file'
    
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    
    try:
        output = subprocess.run(['C:\\Users\\subin\\OneDrive\\Desktop\\AI Coding Agent\\Guide to Agentic AI – Build a Python Coding Agent with OpenAI and Gemini API\\aiagent-gemini\\.venv\\Scripts\\python.exe', file_path], cwd=abs_working_dir, timeout=30, capture_output=True, text=True)
        
        # Extract the results from subprocess output
        final_string = f""
        if output.stdout:
            final_string += f"STDOUT: {output.stdout}"
        if output.stderr:
            final_string += f"STDERR: {output.stderr}"
        
        if output.returncode != 0:
            final_string += f"Process exited with code {output.returncode}"
        
        return final_string if final_string else "No output produced."
        
    except Exception as e:
        return f'Error: executing Python file: {e}'