# file: docstring_parser/common.py:113-146
# asked: {"lines": [113, 114, 116, 118, 119, 120, 121, 122, 124, 125, 126, 128, 129, 130, 131, 134, 135, 136, 137, 138, 139, 141, 142, 143, 144, 145, 146], "branches": [[136, 137], [136, 139], [137, 136], [137, 138], [143, 144], [143, 146], [144, 143], [144, 145]]}
# gained: {"lines": [113, 114, 116, 118, 119, 120, 121, 122, 124, 125, 126, 128, 129, 130, 131, 134, 135, 136, 137, 138, 141, 142, 143, 144, 145], "branches": [[136, 137], [137, 136], [137, 138], [143, 144], [144, 143], [144, 145]]}

import pytest

class TestDocstring:
    @pytest.fixture
    def docstring(self):
        from docstring_parser.common import Docstring, DocstringParam, DocstringRaises, DocstringReturns, DocstringDeprecated
        
        ds = Docstring()
        ds.meta = [
            DocstringParam(['arg1'], 'First argument', 'arg1', 'str', False, None),
            DocstringRaises(['ValueError'], 'If something goes wrong', 'ValueError'),
            DocstringReturns(['return'], 'Return value', 'int', False),
            DocstringDeprecated(['deprecated'], 'This function is deprecated', '1.0')
        ]
        return ds

    def test_params_property(self, docstring):
        params = docstring.params
        assert len(params) == 1
        assert params[0].arg_name == 'arg1'
        assert params[0].description == 'First argument'

    def test_raises_property(self, docstring):
        raises = docstring.raises
        assert len(raises) == 1
        assert raises[0].type_name == 'ValueError'
        assert raises[0].description == 'If something goes wrong'

    def test_returns_property(self, docstring):
        returns = docstring.returns
        assert returns is not None
        assert returns.type_name == 'int'
        assert returns.description == 'Return value'

    def test_deprecation_property(self, docstring):
        deprecation = docstring.deprecation
        assert deprecation is not None
        assert deprecation.version == '1.0'
        assert deprecation.description == 'This function is deprecated'
