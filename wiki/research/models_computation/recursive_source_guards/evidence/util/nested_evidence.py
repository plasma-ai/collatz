"""Recompute the nested-exit certificates from ordinary corpus files."""
import contextlib
import io
import json
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory
from tools import Checker

def run():
    base=Path(__file__).resolve().parent
    assets=base.parent/'assets'
    output=base.parent/'output'
    output.mkdir(exist_ok=True)
    checker=Checker(quiet=True)
    specs=[('exit_checks.py','checks.json'),('exit_extra.py','extra_checks.json'),
           ('exit_transient.py','nonmonotone.json'),('nested_checks.py','verified.json'),
           ('nested_scope.py','return_scope.json'),('third_exits.py','third_adapter.json'),
           ('negative_shadows.py','nested_shadow.json'),('negative_window.py','complete_negative.json')]
    with TemporaryDirectory(prefix='nested_',dir=output) as folder:
        work=Path(folder)
        for program,asset in specs:
            with contextlib.redirect_stdout(io.StringIO()):
                run_path(str(base/program),init_globals={'WORK':work})
            actual=json.loads((work/asset).read_text())
            expected=json.loads((assets/('nested_'+asset)).read_text())
            if not checker.check(program+' exact reconstructed witnesses',actual==expected):
                raise RuntimeError(program+' differs from its retained certificate')
    return checker.finish()
