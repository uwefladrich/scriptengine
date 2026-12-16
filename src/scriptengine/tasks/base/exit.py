"""Exit task for ScriptEngine."""

from scriptengine.exceptions import (
    ScriptEngineStopException,
    ScriptEngineTaskArgumentInvalidError,
)
from scriptengine.tasks.core import Task


class Exit(Task):
    """Exit task, run method throws ScriptEngineStopException with the
    optional exit status (default 0)"""

    def run(self, context):
        msg = self.getarg("msg", context, default="Requesting ScriptEngine to STOP")
        status = self.getarg("status", context, default=0)
        try:
            status = int(status)
        except (TypeError, ValueError):
            self.log_error(f"Invalid exit status: {status!r} (must be an integer)")
            raise ScriptEngineTaskArgumentInvalidError
        if status:
            self.log_error(msg)
        else:
            self.log_info(msg)
        raise ScriptEngineStopException(status)
