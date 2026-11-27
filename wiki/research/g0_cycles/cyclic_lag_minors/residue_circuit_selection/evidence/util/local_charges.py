"""Re-derive every selected form from its actual local rows at the minimum.

Forward rows use powers of two and backward rows powers of three. This avoids
charging a wrapped phase as though its only affine description traversed the
entire period. No source numerator enters the symbolic coefficients.
"""
from checks import require
import circuit_paths
import json
import math
from fractions import Fraction as F
from pathlib import Path
from residue_circuits import data_source,local_check,ASSET

HERE=circuit_paths.OUTPUT


def affine_rows(bits,indices):
    rows={0:(F(1),F(0))};N=len(bits)
    for i in range(max([0]+indices)):
        a,b=rows[i];p=3 if bits[i%N] else 1
        rows[i+1]=(p*a/2,(p*b+bits[i%N])/2)
    for i in range(-1,min([0]+indices)-1,-1):
        a,b=rows[i+1];p=3 if bits[i%N] else 1
        rows[i]=(2*a/p,(2*b-bits[i%N])/p)
    return rows
