import os
from typing import Annotated

# Base directory for the agent's files is the root of the project (one level up from app/)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _resolve_path(relative_path: str) -> str:
    """Resolves a relative path to an absolute path within the project base directory.
    Ensures that the path is within the base directory.
    """
    absolute_path = os.path.abspath(os.path.join(BASE_DIR, relative_path))
    if not absolute_path.startswith(BASE_DIR):
        raise ValueError(f"Path '{relative_path}' is outside the project base directory.")
    return absolute_path

def read_file(filepath: Annotated[str, "Relative path to the file to read (e.g. 'journal/2026-06-28.md')"]) -> str:
    """Reads the contents of a file."""
    try:
        path = _resolve_path(filepath)
        if not os.path.exists(path):
            return f"Error: File '{filepath}' does not exist."
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

def write_file(filepath: Annotated[str, "Relative path to the file to write to"], content: Annotated[str, "The complete content to write to the file"]) -> str:
    """Writes content to a file, overwriting it if it already exists."""
    try:
        path = _resolve_path(filepath)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Successfully wrote to {filepath}"
    except Exception as e:
        return f"Error writing file: {str(e)}"

def append_file(filepath: Annotated[str, "Relative path to the file to append to"], content: Annotated[str, "The content to append"]) -> str:
    """Appends content to the end of a file. Creates the file if it does not exist."""
    try:
        path = _resolve_path(filepath)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        # Ensure we add a newline if the file exists and doesn't end with one
        prefix = ""
        if os.path.exists(path):
             with open(path, 'r', encoding='utf-8') as f:
                 f.seek(0, os.SEEK_END)
                 if f.tell() > 0:
                     f.seek(f.tell() - 1, os.SEEK_SET)
                     if f.read(1) != '\n':
                         prefix = "\n"
                         
        with open(path, 'a', encoding='utf-8') as f:
            f.write(prefix + content)
        return f"Successfully appended to {filepath}"
    except Exception as e:
        return f"Error appending to file: {str(e)}"

def list_directory(directory: Annotated[str, "Relative path to the directory to list (e.g. 'learnings/inbox/')"]) -> str:
    """Lists the files and subdirectories in a given directory."""
    try:
        path = _resolve_path(directory)
        if not os.path.exists(path):
            return f"Error: Directory '{directory}' does not exist."
        if not os.path.isdir(path):
            return f"Error: '{directory}' is not a directory."
        items = os.listdir(path)
        return f"Contents of {directory}:\n" + "\n".join(items) if items else f"Directory {directory} is empty."
    except Exception as e:
        return f"Error listing directory: {str(e)}"
