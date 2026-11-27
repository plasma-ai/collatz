"""Portable exact inputs and output paths; no cached success is a premise."""
from pathlib import Path
import importlib.util
import json
HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
INPUTS = json.loads((HERE / "assets/native_inputs.json").read_text())
GUARDS = ROOT / "wiki/research/models_computation/recursive_source_guards/evidence"
spec = importlib.util.spec_from_file_location("native_exit_steering", GUARDS / "util/steering_core.py")
steering = importlib.util.module_from_spec(spec)
spec.loader.exec_module(steering)
RETURN_WORD = steering.RETURN_WORD
ZERO = steering.ZERO
step, word_map, residue, retained_profile = steering.step, steering.word_map, steering.residue, steering.retained_profile

def params(j):
    N = 181549864782 + 188286357654*j
    if j<0 or N%3: raise ArithmeticError("native exponent parameter")
    A = 2*N//3+2
    return {"j": j, "N": N, "A": A}

def native_word(A, offset, length, constant):
    x=(pow(3,A+offset,1<<length)+constant)%(1<<length)
    out=[]
    for _ in range(length):
        p=x&1;out.append(str(p));x=(3*x+1)//2 if p else x//2
    return "".join(out)
