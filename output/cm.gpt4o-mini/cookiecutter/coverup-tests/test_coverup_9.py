# file: cookiecutter/find.py:10-31
# asked: {"lines": [], "branches": [[22, 21]]}
# gained: {"lines": [], "branches": [[22, 21]]}

import os
import pytest
from cookiecutter.exceptions import NonTemplatedInputDirException
from cookiecutter.find import find_template

@pytest.fixture
def mock_repo_dir(tmp_path):
    """Fixture to create a temporary directory for testing."""
    repo_dir = tmp_path / "repo"
    repo_dir.mkdir()
    return repo_dir

def test_find_template_success(mock_repo_dir, monkeypatch):
    """Test successful template finding."""
    # Create a mock template directory
    (mock_repo_dir / "cookiecutter-template-{{cookiecutter.project_name}}").mkdir()
    
    # Mock os.listdir to return our mock directory contents
    monkeypatch.setattr(os, 'listdir', lambda x: [str(mock_repo_dir / "cookiecutter-template-{{cookiecutter.project_name}}")])
    
    result = find_template(str(mock_repo_dir))
    assert result == str(mock_repo_dir / "cookiecutter-template-{{cookiecutter.project_name}}")

def test_find_template_no_template(mock_repo_dir):
    """Test that NonTemplatedInputDirException is raised when no template is found."""
    with pytest.raises(NonTemplatedInputDirException):
        find_template(str(mock_repo_dir))

def test_find_template_multiple_templates(mock_repo_dir, monkeypatch):
    """Test finding the first valid template in multiple candidates."""
    # Create multiple mock template directories
    (mock_repo_dir / "not-a-template").mkdir()
    (mock_repo_dir / "cookiecutter-template-{{cookiecutter.project_name}}").mkdir()
    (mock_repo_dir / "cookiecutter-template-{{cookiecutter.other}}").mkdir()
    
    # Mock os.listdir to return our mock directory contents
    monkeypatch.setattr(os, 'listdir', lambda x: [
        str(mock_repo_dir / "not-a-template"),
        str(mock_repo_dir / "cookiecutter-template-{{cookiecutter.project_name}}"),
        str(mock_repo_dir / "cookiecutter-template-{{cookiecutter.other}}")
    ])
    
    result = find_template(str(mock_repo_dir))
    assert result == str(mock_repo_dir / "cookiecutter-template-{{cookiecutter.project_name}}")
