"""One shared, optimization-safe obligation recorder for the finite tests."""

from tools import Checker

checker = Checker(quiet=True)


def check(condition, message):
    name = message[0] if isinstance(message, tuple) else str(message)
    if not checker.check(str(name), bool(condition)):
        # Do not stringify enormous witness integers on the success path.
        raise RuntimeError('Failed evidence obligation: ' + str(name))
