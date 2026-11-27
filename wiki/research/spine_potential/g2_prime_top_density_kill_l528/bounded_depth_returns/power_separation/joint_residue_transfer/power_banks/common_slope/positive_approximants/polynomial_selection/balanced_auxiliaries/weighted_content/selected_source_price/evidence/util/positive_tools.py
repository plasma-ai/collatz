"""Numerical proposals accepted only after exact rational certification."""

from checks import require
import warnings
from fractions import Fraction as F
from math import gcd, lcm
import numpy as np
from flint import fmpq_mat
from scipy.optimize import linprog, OptimizeWarning
from arithmetic import dot


def lp(c, Aeq, beq, Aub=None, bub=None):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", OptimizeWarning)
        return linprog(
            c,
            A_eq=np.array(Aeq, dtype=float),
            b_eq=np.array(beq, dtype=float),
            A_ub=None if Aub is None else np.array(Aub, dtype=float),
            b_ub=bub,
            bounds=(0, None),
            method="highs",
            options=dict(threads=1),
        )


def exact_positive_kernel(D, objective=None):
    m = len(D[0])
    opts = dict(threads=1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", OptimizeWarning)
        result = linprog(
            np.zeros(m) if objective is None else objective,
            A_eq=np.array(D + [[1] * m], dtype=float),
            b_eq=np.array([0] * len(D) + [1], dtype=float),
            bounds=(0, None),
            method="highs-ds",
            options=opts,
        )
    if result.success:
        support = [j for j, z in enumerate(result.x) if z > 1e-08]
        A = fmpq_mat([[row[j] for j in support] for row in D + [[1] * m]])
        v = fmpq_mat(len(D) + 1, 1, [0] * len(D) + [1])
        sol = (A.transpose() * A).solve(A.transpose() * v)
        require("A * sol == v", A * sol == v)
        coef = [F(int(sol[j, 0].p), int(sol[j, 0].q)) for j in range(len(support))]
        require("all((z > 0 for z in coef))", all((z > 0 for z in coef)))
        den = lcm(*(z.denominator for z in coef))
        C = [0] * m
        for j, z in zip(support, coef):
            C[j] = int(z * den)
        g = gcd(*C)
        C = [z // g for z in C]
        require(
            "all((dot(row, C) == 0 for row in D)) and min(C) >= 0 and (max(C) > 0)",
            all((dot(row, C) == 0 for row in D)) and min(C) >= 0 and (max(C) > 0),
        )
        return (C, None)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", OptimizeWarning)
        sep = linprog(
            np.zeros(len(D)),
            A_ub=-np.array(D, dtype=float).T,
            b_ub=-np.ones(m),
            bounds=[(None, None)] * len(D),
            method="highs-ds",
            options=opts,
        )
    require("sep.success", sep.success)
    for scale in (10**6, 10**9, 10**12, 10**15):
        w = [round(z * scale) for z in sep.x]
        vals = [sum((w[i] * D[i][j] for i in range(len(D)))) for j in range(m)]
        if min(vals) > 0:
            g = gcd(*w)
            w = [z // g for z in w]
            require(
                "all((sum((w[i] * D[i][j] for i in range(len(D)))) > 0 for j in range(m)))",
                all(
                    (sum((w[i] * D[i][j] for i in range(len(D)))) > 0 for j in range(m))
                ),
            )
            return (None, w)
    raise ArithmeticError("No exact separating certificate reconstructed")
