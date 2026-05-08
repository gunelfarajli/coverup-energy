# file: cookiecutter/prompt.py:122-156
# asked: {"lines": [122, 139, 140, 141, 142, 143, 144, 146, 148, 149, 150, 151, 153, 155, 156], "branches": [[139, 140], [139, 141], [141, 142], [141, 148], [148, 149], [148, 150], [150, 151], [150, 153]]}
# gained: {"lines": [122, 139, 140, 141, 142, 143, 144, 146, 148, 149, 150, 151, 153, 155, 156], "branches": [[139, 140], [139, 141], [141, 142], [141, 148], [148, 149], [148, 150], [150, 151], [150, 153]]}

import pytest
from jinja2 import Environment, Template
from cookiecutter.prompt import render_variable

@pytest.fixture
def jinja_env():
    return Environment()

def test_render_variable_none(jinja_env):
    result = render_variable(jinja_env, None, {})
    assert result is None

def test_render_variable_dict(jinja_env):
    raw = {'key1': 'value1', 'key2': 'value2'}
    cookiecutter_dict = {}
    result = render_variable(jinja_env, raw, cookiecutter_dict)
    assert isinstance(result, dict)
    assert 'key1' in result
    assert 'key2' in result
    assert result['key1'] == 'value1'
    assert result['key2'] == 'value2'

def test_render_variable_list(jinja_env):
    raw = ['value1', 'value2']
    cookiecutter_dict = {}
    result = render_variable(jinja_env, raw, cookiecutter_dict)
    assert isinstance(result, list)
    assert result == ['value1', 'value2']

def test_render_variable_non_string(jinja_env):
    raw = 123
    cookiecutter_dict = {}
    result = render_variable(jinja_env, raw, cookiecutter_dict)
    assert result == '123'

def test_render_variable_template(jinja_env):
    raw = '{{ cookiecutter.project_name }}'
    cookiecutter_dict = {'project_name': 'Test Project'}
    result = render_variable(jinja_env, raw, cookiecutter_dict)
    assert result == 'Test Project'
