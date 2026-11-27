"""Reconstruct finite terminal clauses, controlled corridors and native obstructions.

Exact integer and Fraction arithmetic; no saved success flag is consumed.
All mathematical obligations raise on failure, including under optimized Python.
The finite panels supplement the written universal proofs and do not assert
native occurrence for a prescribed original or global extinction.
"""
import contextlib
import io
import json
import sys
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory
from tools import Checker


def run(mode='all'):
    base = Path(__file__).resolve().parent
    evidence = base.parent
    sys.path.insert(0, str(evidence))
    output = evidence/'output'
    output.mkdir(exist_ok=True)
    checker = Checker(quiet=True)
    panels = {
        'terminal': ('terminal_verify', 'general_quarter', 'swapped_splice'),
        'corridors': ('guard_steering', 'reserve_corridors'),
        'obstructions': ('original_guards', 'cofactor_original', 'cofactor_charge',
                         'full_shadow', 'admit_offsets', 'adaptive_centers',
                         'reset_steering', 'return_grammar'),
    }
    names = tuple(n for group in panels.values() for n in group) if mode == 'all' else panels[mode]
    with TemporaryDirectory(prefix='steering_', dir=output) as folder:
        for name in names:
            with contextlib.redirect_stdout(io.StringIO()):
                run_path(str(base/('steering_'+name+'.py')),
                         init_globals={'WORK': Path(folder)}, run_name='__main__')
            actual = json.loads((Path(folder)/(name+'.json')).read_text())
            expected = json.loads((evidence/'assets'/('steering_'+name+'.json')).read_text())
            if not checker.check(name+' exact witness reconstruction', actual == expected):
                raise ArithmeticError(name+' reconstructed witness differs')
            print(name+': exact native and affine obligations passed')
    return checker.finish()
