# file: dataclasses_json/undefined.py:59-73
# asked: {"lines": [59, 60, 65, 66, 67, 68, 69, 70, 71, 72, 73], "branches": [[70, 71], [70, 73]]}
# gained: {"lines": [59, 60, 65, 66, 67, 68, 69, 70, 71, 72, 73], "branches": [[70, 71], [70, 73]]}

import pytest
from dataclasses_json.undefined import _RaiseUndefinedParameters, UndefinedParameterError, _UndefinedParameterAction

class DummyClass:
    pass

def test_handle_from_dict_with_defined_parameters(mocker):
    mocker.patch.object(_UndefinedParameterAction, '_separate_defined_undefined_kvs', return_value=({'a': 1}, {}))
    result = _RaiseUndefinedParameters.handle_from_dict(DummyClass, {'a': 1})
    assert result == {'a': 1}

def test_handle_from_dict_with_undefined_parameters(mocker):
    mocker.patch.object(_UndefinedParameterAction, '_separate_defined_undefined_kvs', return_value=({}, {'b': 2}))
    with pytest.raises(UndefinedParameterError, match="Received undefined initialization arguments {'b': 2}"):
        _RaiseUndefinedParameters.handle_from_dict(DummyClass, {'b': 2})
