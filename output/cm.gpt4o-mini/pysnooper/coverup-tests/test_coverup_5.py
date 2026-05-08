# file: pysnooper/tracer.py:136-145
# asked: {"lines": [136, 137, 138, 139, 141, 142, 143, 144, 145], "branches": []}
# gained: {"lines": [136, 137, 141], "branches": []}

import pytest
from pysnooper import pycompat
from io import open

class FileWriter(object):
    def __init__(self, path, overwrite):
        self.path = pycompat.text_type(path)
        self.overwrite = overwrite

    def write(self, s):
        with open(self.path, 'w' if self.overwrite else 'a', encoding='utf-8') as output_file:
            output_file.write(s)
        self.overwrite = False

@pytest.fixture
def file_writer(tmp_path):
    # Create a temporary file path
    path = tmp_path / "test_file.txt"
    return FileWriter(path, True)

def test_write_overwrite(file_writer):
    file_writer.write("Hello, World!")
    with open(file_writer.path, 'r', encoding='utf-8') as f:
        content = f.read()
    assert content == "Hello, World!"
    assert not file_writer.overwrite  # Check that overwrite is set to False

def test_write_append(file_writer):
    file_writer.overwrite = False  # Set to append mode
    file_writer.write("Hello, ")
    file_writer.write("World!")
    with open(file_writer.path, 'r', encoding='utf-8') as f:
        content = f.read()
    assert content == "Hello, World!"  # Check combined content
    assert not file_writer.overwrite  # Check that overwrite is still set to False
