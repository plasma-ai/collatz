"""Source-coupled horizon screen with divide-and-conquer affine composition.

No all-channel conclusion is made here. It keeps complete original words and
checks selected actual coordinates. A survivor is handed to a full checker.
"""

from common import HERE, ROOT, WORD, require

import json
import os
from pathlib import Path
import random
import sys
import time
from chan import channels, mpz, stream
from gmpy2 import mpfr
from fast_channel import batch_invert, fast_visits


def compose(w):
    if len(w) <= 64:
        s = mpz(0)
        a = 0
        for e in w:
            s = 3 * s + (mpz(1) << a)
            a += e
        return (a, mpz(3) ** len(w), s)
    m = len(w) // 2
    a, p, s = compose(w[:m])
    b, q, t = compose(w[m:])
    return (a + b, p * q, q * s + (t << a))
