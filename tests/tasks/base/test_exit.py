import pytest

from scriptengine.exceptions import (
    ScriptEngineStopException,
    ScriptEngineTaskArgumentInvalidError,
)
from scriptengine.tasks.base.exit import Exit


def test_exit_default_status():
    with pytest.raises(ScriptEngineStopException) as e:
        Exit().run({})
    assert e.value.status == 0


@pytest.mark.parametrize("status, expected", [(1, 1), ("2", 2), ("{{ code }}", 3)])
def test_exit_status(status, expected):
    with pytest.raises(ScriptEngineStopException) as e:
        Exit({"status": status}).run({"code": 3})
    assert e.value.status == expected


def test_exit_invalid_status():
    with pytest.raises(ScriptEngineTaskArgumentInvalidError):
        Exit({"status": "foo"}).run({})
