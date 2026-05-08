# file: pysnooper/tracer.py:136-145
# asked: {"lines": [142, 143, 144, 145], "branches": []}
# gained: {"lines": [142, 143, 144, 145], "branches": []}

import pytest
from pysnooper.tracer import FileWriter
import os

@pytest.fixture
def temp_file(tmp_path):
    return tmp_path / "test_file.txt"

def test_file_writer_overwrite(temp_file):
    writer = FileWriter(temp_file, overwrite=True)
    writer.write("First write")
    with open(temp_file, 'r', encoding='utf-8') as f:
        assert f.read() == "First write"
    writer.overwrite = True  # Ensure overwrite is set to True again
    writer.write("Second write")
    with open(temp_file, 'r', encoding='utf-8') as f:
        assert f.read() == "Second write"

def test_file_writer_append(temp_file):
    writer = FileWriter(temp_file, overwrite=False)
    writer.write("First write")
    with open(temp_file, 'r', encoding='utf-8') as f:
        assert f.read() == "First write"
    writer.write("Second write")
    with open(temp_file, 'r', encoding='utf-8') as f:
        assert f.read() == "First writeSecond write"
