# file: cookiecutter/find.py:10-31
# asked: {"lines": [10, 16, 18, 20, 21, 22, 23, 24, 26, 27, 28, 29, 31], "branches": [[21, 22], [21, 26], [22, 21], [22, 23], [26, 27], [26, 31]]}
# gained: {"lines": [10, 16, 18, 20, 21, 22, 23, 24, 26, 27, 28, 29, 31], "branches": [[21, 22], [21, 26], [22, 23], [26, 27], [26, 31]]}

import os
import pytest
from cookiecutter.exceptions import NonTemplatedInputDirException
from cookiecutter.find import find_template

@pytest.fixture
def mock_repo_dir(tmp_path):
    """Fixture to create a temporary directory for testing."""
    return tmp_path

def test_find_template_success(mock_repo_dir, monkeypatch):
    """Test successful template finding."""
    # Create a mock template directory
    template_dir = mock_repo_dir / 'cookiecutter-template-{{cookiecutter.project_name}}'
    template_dir.mkdir()
    
    # Mock os.listdir to return our template directory
    monkeypatch.setattr(os, 'listdir', lambda x: [str(template_dir.name)])
    
    result = find_template(str(mock_repo_dir))
    
    assert result == str(template_dir)
    assert os.path.exists(result)

def test_find_template_no_template(mock_repo_dir):
    """Test raising NonTemplatedInputDirException when no template is found."""
    with pytest.raises(NonTemplatedInputDirException):
        find_template(str(mock_repo_dir))

def test_find_template_multiple_templates(mock_repo_dir, monkeypatch):
    """Test finding the first valid template in multiple candidates."""
    # Create multiple mock template directories
    valid_template = mock_repo_dir / 'cookiecutter-template-{{cookiecutter.project_name}}'
    invalid_template = mock_repo_dir / 'not-a-template'
    valid_template.mkdir()
    invalid_template.mkdir()
    
    # Mock os.listdir to return both directories
    monkeypatch.setattr(os, 'listdir', lambda x: [str(valid_template.name), str(invalid_template.name)])
    
    result = find_template(str(mock_repo_dir))
    
    assert result == str(valid_template)
    assert os.path.exists(result)
