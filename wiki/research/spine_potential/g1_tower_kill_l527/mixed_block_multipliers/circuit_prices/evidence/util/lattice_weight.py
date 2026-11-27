"""Grow both signs of all mixed circuit coordinates, with unrestricted time.

Every nontrivial spatial coset begins at time one; no hidden delay restriction
on the multiplier is imposed. Exact complete gradients bound the infinite
time-Hardy infimum on the whole lattice, not merely the fitted dictionaries.
"""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json
from . import circuit_price as C
from .circuit_repair import EDGES, W, project_weight

OUT=Path(__file__).resolve().parents[1] / 'output'

def lattice_weight(N):
    p=project_weight(N,[W]+EDGES,C.ONE)
    out={}
    for coord,value in p.items():
        time=coord[0]+sum(z*e[0] for z,e in zip(coord[1:],EDGES))
        C.require(value.denominator==1,'integer complete projected weight')
        out[time,coord[1:]]=int(value)
    return out
