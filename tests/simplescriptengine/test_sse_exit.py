import pytest
import yaml

from scriptengine.engines import SimpleScriptEngine
from scriptengine.yaml.parser import parse


def from_yaml(string):
    return parse(yaml.load(string, Loader=yaml.FullLoader))


@pytest.mark.parametrize("args, status", [("{}", 0), ("{status: 3}", 3)])
def test_sse_exit_status(args, status):
    s = from_yaml(f"- base.exit: {args}")
    with pytest.raises(SystemExit) as e:
        SimpleScriptEngine().run(s, context={})
    assert (e.value.code or 0) == status


def test_sse_task_error_status():
    s = from_yaml("- base.command: {name: sh, args: [-c, 'exit 3']}")
    with pytest.raises(SystemExit) as e:
        SimpleScriptEngine().run(s, context={})
    assert e.value.code == 1
