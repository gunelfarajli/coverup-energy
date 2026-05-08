# file: pytutils/env.py:13-41
# asked: {"lines": [13, 27, 28, 30, 31, 33, 34, 35, 37, 38, 39, 41], "branches": [[27, 0], [27, 28], [30, 27], [30, 31], [34, 35], [34, 37], [38, 39], [38, 41]]}
# gained: {"lines": [13, 27, 28, 30, 31, 33, 34, 35, 37, 38, 39, 41], "branches": [[27, 0], [27, 28], [30, 27], [30, 31], [34, 35], [34, 37], [38, 39], [38, 41]]}

import pytest
from pytutils.env import parse_env_file_contents

def test_parse_env_file_contents_single_quotes():
    lines = ["TEST='value_with_single_quotes'"]
    result = dict(parse_env_file_contents(lines))
    assert result == {'TEST': 'value_with_single_quotes'}

def test_parse_env_file_contents_double_quotes():
    lines = ['TEST="value_with_double_quotes"']
    result = dict(parse_env_file_contents(lines))
    assert result == {'TEST': 'value_with_double_quotes'}

def test_parse_env_file_contents_escaped_characters():
    lines = ['TEST="value_with_escaped_\\$dollar"']
    result = dict(parse_env_file_contents(lines))
    assert result == {'TEST': 'value_with_escaped_$dollar'}

def test_parse_env_file_contents_no_quotes():
    lines = ['TEST=value_without_quotes']
    result = dict(parse_env_file_contents(lines))
    assert result == {'TEST': 'value_without_quotes'}

def test_parse_env_file_contents_multiple_lines():
    lines = [
        'TEST1=value1',
        "TEST2='value2_with_single_quotes'",
        'TEST3="value3_with_double_quotes"',
        'TEST4=value4'
    ]
    result = dict(parse_env_file_contents(lines))
    assert result == {
        'TEST1': 'value1',
        'TEST2': 'value2_with_single_quotes',
        'TEST3': 'value3_with_double_quotes',
        'TEST4': 'value4'
    }

def test_parse_env_file_contents_empty_line():
    lines = ['TEST=value', '', 'ANOTHER=value2']
    result = dict(parse_env_file_contents(lines))
    assert result == {
        'TEST': 'value',
        'ANOTHER': 'value2'
    }
