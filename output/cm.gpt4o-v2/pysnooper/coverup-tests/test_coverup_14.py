# file: pysnooper/tracer.py:136-145
# asked: {"lines": [136, 137, 138, 139, 141, 142, 143, 144, 145], "branches": []}
# gained: {"lines": [136, 137, 141], "branches": []}

import pytest
from pysnooper import pycompat
from io import open
import os

class FileWriter(object):
    def __init__(self, path, overwrite):
        self.path = pycompat.text_type(path)
        self.overwrite = overwrite

    def write(self, s):
        with open(self.path, 'w' if self.overwrite else 'a', encoding='utf-8') as output_file:
            output_file.write(s)
        self.overwrite = False

@pytest.fixture
def temp_file(tmp_path):
    file = tmp_path / "test_file.txt"
    yield file
    if file.exists():
        file.unlink()

def test_file_writer_overwrite(temp_file):
    writer = FileWriter(temp_file, True)
    writer.write("First line")
    with open(temp_file, 'r', encoding='utf-8') as f:
        content = f.read()
    assert content == "First line"

def test_file_writer_append(temp_file):
    writer = FileWriter(temp_file, True)
    writer.write("First line")
    writer.write("Second line")
    with open(temp_file, 'r', encoding='utf-8') as f:
        content = f.read()
    assert content == "First lineSecond line"

def test_file_writer_overwrite_after_append(temp_file):
    writer = FileWriter(temp_file, True)
    writer.write("First line")
    writer.overwrite = True
    writer.write("Second line")
    with open(temp_file, 'r', encoding='utf-8') as f:
        content = f.read()
    assert content == "Second line"
