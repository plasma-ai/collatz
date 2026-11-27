"""Boundary-generated power-window diagnostic; not a full frequency sum."""

import json
import math

import numpy as np
from scipy.signal import lfilter


def geom_half_line(f):
    return lfilter([0.0, 0.5], [1.0, -0.5], f)


def run(output):
    maximum = 1024
    low = -4*maximum
    high = math.ceil(1.7*maximum)
    exponents = np.arange(low, high+1)
    f = np.ones(len(exponents))
    rows = []
    for n in range(2, maximum+1, 2):
        q = 3**n
        r = pow(2, low, q)
        phases = np.empty(len(exponents))
        for j in range(len(exponents)):
            phases[j] = r / q
            r = 2*r % q
        phi = 7/8+np.cos(2*np.pi*phases)/8
        f = geom_half_line(geom_half_line(phi*f))
        if n in [16,32,64,128,256,512,1024]:
            eligible = np.logical_and(exponents >= 0, exponents <= math.ceil(n*math.log2(3))+16)
            indexes = np.flatnonzero(eligible)
            i = int(indexes[np.argmax(f[eligible])])
            aa = geom_half_line(geom_half_line(f))
            scale = f[i]
            weights = (f[eligible]/scale)**64
            rows.append({"n":n,"exponent":int(exponents[i]),"maximum_in_window":float(f[i]),
                         "negative_log_over_n":float(-math.log(f[i])/n),
                         "window_smoothing_ratio":float(np.sum((aa[eligible]/scale)**64)/np.sum(weights)),
                         "peak_smoothing_ratio":float((aa[i]/f[i])**64),
                         "scope":"powers 2^e with 0<=e<=ceil(n log2 3)+16 only; floating, uncertified"})
            print(json.dumps(rows[-1]),flush=True)
    (output / 'press_power_window_results.json').write_text(json.dumps(rows,indent=2)+'\n')
