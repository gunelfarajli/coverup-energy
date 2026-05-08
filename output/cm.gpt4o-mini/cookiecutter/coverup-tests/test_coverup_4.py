# file: cookiecutter/replay.py:12-16
# asked: {"lines": [12, 14, 15, 16], "branches": []}
# gained: {"lines": [12, 14, 15, 16], "branches": []}

import os
import pytest

from cookiecutter.replay import get_file_name

@pytest.fixture
def setup_replay_dir(tmp_path):
    replay_dir = tmp_path / "replay"
    replay_dir.mkdir()
    return replay_dir

def test_get_file_name_without_json_suffix(setup_replay_dir):
    replay_dir = setup_replay_dir
    template_name = "test_template"
    expected_file_name = os.path.join(replay_dir, "test_template.json")
    
    result = get_file_name(replay_dir, template_name)
    
    assert result == expected_file_name

def test_get_file_name_with_json_suffix(setup_replay_dir):
    replay_dir = setup_replay_dir
    template_name = "test_template.json"
    expected_file_name = os.path.join(replay_dir, "test_template.json")
    
    result = get_file_name(replay_dir, template_name)
    
    assert result == expected_file_name
