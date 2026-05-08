# file: pysnooper/tracer.py:206-235
# asked: {"lines": [206, 207, 208, 209, 211, 212, 213, 214, 215, 216, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235], "branches": [[228, 230], [228, 231]]}
# gained: {"lines": [206, 207, 208, 209, 211, 212, 213, 214, 215, 216, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235], "branches": [[228, 230], [228, 231]]}

import pytest
from pysnooper.tracer import Tracer
from pysnooper.variables import CommonVariable, Exploding
from pysnooper import pycompat

def test_tracer_init_with_defaults():
    tracer = Tracer()
    assert tracer._write is not None
    assert tracer.watch == []
    assert tracer.frame_to_local_reprs == {}
    assert tracer.start_times == {}
    assert tracer.depth == 1
    assert tracer.prefix == ''
    assert tracer.thread_info is False
    assert tracer.thread_info_padding == 0
    assert tracer.target_codes == set()
    assert tracer.target_frames == set()
    assert hasattr(tracer, 'thread_local')
    assert tracer.custom_repr == ()
    assert tracer.last_source_path is None
    assert tracer.max_variable_length == 100
    assert tracer.normalize is False
    assert tracer.relative_time is False

def test_tracer_init_with_custom_values():
    custom_watch = ('var1', 'var2')
    custom_watch_explode = ('var3',)
    custom_repr = ('repr1', 'repr2')
    tracer = Tracer(output='log.txt', watch=custom_watch, watch_explode=custom_watch_explode, depth=2,
                    prefix='DEBUG: ', overwrite=True, thread_info=True, custom_repr=custom_repr,
                    max_variable_length=200, normalize=True, relative_time=True)
    assert tracer._write is not None
    assert len(tracer.watch) == 3
    assert isinstance(tracer.watch[0], CommonVariable)
    assert isinstance(tracer.watch[1], CommonVariable)
    assert isinstance(tracer.watch[2], Exploding)
    assert tracer.depth == 2
    assert tracer.prefix == 'DEBUG: '
    assert tracer.thread_info is True
    assert tracer.thread_info_padding == 0
    assert tracer.custom_repr == custom_repr
    assert tracer.max_variable_length == 200
    assert tracer.normalize is True
    assert tracer.relative_time is True

def test_tracer_init_with_invalid_custom_repr():
    custom_repr = ('repr1', 123)
    tracer = Tracer(custom_repr=custom_repr)
    assert tracer.custom_repr == (custom_repr,)

def test_tracer_init_with_callable_output():
    def custom_write(s):
        pass
    tracer = Tracer(output=custom_write)
    assert tracer._write == custom_write

def test_tracer_init_with_invalid_overwrite():
    with pytest.raises(Exception, match='`overwrite=True` can only be used when writing content to file.'):
        Tracer(output=lambda x: x, overwrite=True)
