
import pytest

from src.project_reader import read_python_files


def test_read_single_python_file(tmp_path):
    # Arrange
    project = tmp_path / "project"
    project.mkdir()

    file = project / "main.py"
    file.write_text("print('Hello')", encoding="utf-8")

    # Act
    result = read_python_files(project)

    # Assert
    assert len(result) == 1
    assert result["main.py"] == "print('Hello')"


def test_read_python_files_in_subdirectories(tmp_path):
    # Arrange
    project = tmp_path / "project"
    services = project / "services"
    services.mkdir(parents=True)

    file = services / "user.py"
    file.write_text("def get_user():\n    pass", encoding="utf-8")

    # Act
    result = read_python_files(project)

    # Assert
    assert len(result) == 1
    assert "services" in list(result.keys())[0]
    assert "def get_user()" in result[list(result.keys())[0]]


def test_ignore_non_python_files(tmp_path):
    # Arrange
    project = tmp_path / "project"
    project.mkdir()

    (project / "main.py").write_text("print('Hello')", encoding="utf-8")
    (project / "notes.txt").write_text("Some notes", encoding="utf-8")

    # Act
    result = read_python_files(project)

    # Assert
    assert len(result) == 1
    assert "main.py" in result


def test_ignore_virtual_environment(tmp_path):
    # Arrange
    project = tmp_path / "project"
    venv = project / "venv"
    venv.mkdir(parents=True)

    (project / "main.py").write_text("print('Hello')", encoding="utf-8")
    (venv / "library.py").write_text("print('Library')", encoding="utf-8")

    # Act
    result = read_python_files(project)

    # Assert
    assert len(result) == 1
    assert "main.py" in result


def test_empty_project_returns_empty_dictionary(tmp_path):
    # Arrange
    project = tmp_path / "empty_project"
    project.mkdir()

    # Act
    result = read_python_files(project)

    # Assert
    assert result == {}


def test_nonexistent_project_raises_error(tmp_path):
    # Arrange
    project = tmp_path / "does_not_exist"

    # Act & Assert
    with pytest.raises(FileNotFoundError):
        read_python_files(project)


def test_file_path_instead_of_directory_raises_error(tmp_path):
    # Arrange
    file = tmp_path / "example.py"
    file.write_text("print('Hello')", encoding="utf-8")

    # Act & Assert
    with pytest.raises(NotADirectoryError):
        read_python_files(file)
