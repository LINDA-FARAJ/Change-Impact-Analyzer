
from pathlib import Path


def read_python_files(project_path):
    """
    Read all Python files inside a project directory.

    Args:
        project_path: Path to the project directory.

    Returns:
        A dictionary where:
        - Key: relative file path
        - Value: file content as text
    """
    project_path = Path(project_path)

    if not project_path.exists():
        raise FileNotFoundError(
            f"Project directory does not exist: {project_path}"
        )

    if not project_path.is_dir():
        raise NotADirectoryError(
            f"Path is not a directory: {project_path}"
        )

    ignored_directories = {
        "venv",
        ".venv",
        "__pycache__",
        ".git",
    }

    python_files = {}

    for file_path in project_path.rglob("*.py"):

        # Ignore files located inside excluded directories
        if any(
            part in ignored_directories
            for part in file_path.relative_to(project_path).parts
        ):
            continue

        relative_path = file_path.relative_to(project_path)

        content = file_path.read_text(encoding="utf-8")

        python_files[str(relative_path)] = content

    return python_files
