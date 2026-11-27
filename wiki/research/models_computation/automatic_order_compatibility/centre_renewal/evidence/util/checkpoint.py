"""A guarded comparison for contracting/escaping U phases and all halvings.

Ranks are natural pairs, calculated from one ordinary source. The uncovered
expanding phase is an explicit infinite arithmetic progression. This is not
an all-edge comparison for Collatz, or even for the unrestricted U,E system.
"""

from pathlib import Path
import json

from .checks import path, require, v2
from .transport import U


HERE = Path(__file__).resolve().parent


def run_length(A):
    require(A > 0, 'ordinary positive top')
    return v2(17*A+65)//6


def g(A):
    require(A % 64 == 15, 'literal U return guard')
    return (81*A+65)//64


def phase(A):
    r = run_length(A)
    require(r > 0, 'enabled U phase')
    z = (17*A+65) >> (6*r)
    numerator = 81**r*z-65
    require(numerator > 0 and numerator % 17 == 0, 'phase boundary integrality')
    B = numerator//17
    require(run_length(B) == 0, 'maximal U run')
    s = v2(B)
    C = B >> s
    return dict(A=A, r=r, B=B, s=s, C=C,
                terminal=run_length(C) == 0, contracting=C < A)


def rank(A):
    if A % 2 == 0:
        s = v2(A)
        C = A >> s
        return (0 if run_length(C) == 0 else C, s)
    r = run_length(A)
    if r == 0:
        return (0,0)
    data = phase(A)
    if data['terminal']:
        return (0, data['r']+data['s'])
    if data['contracting']:
        return (data['C'], data['r']+data['s'])
    # The comparison stops at these actual states; their U edge is omitted.
    return (0,0)


def exit_clock(A, cap):
    """Exact macro clock if a raw terminal is reached within cap U phases."""
    clock = 0
    while A % 2 == 0:
        s = v2(A)
        A >>= s
        clock += s
    if run_length(A) == 0:
        return clock
    for _ in range(cap):
        data = phase(A)
        clock += data['r']+data['s']
        A = data['C']
        if data['terminal']:
            return clock
    return None


def patched_rank(A, cap):
    clock = exit_clock(A, cap)
    return (0,clock) if clock is not None else rank(A)


def repeated_expansion(j):
    """j expanding U^3,E phases followed by a raw terminal, on one source."""
    require(j >= 1, 'positive repeated phase count')
    a, d, c = 81**3, 2*64**3, 1029665
    D = a-d
    require(D == 7153, 'expanding return difference')
    aj, dj = a**j, d**j
    Pj = c*(aj-dj)//D
    require(Pj*D == c*(aj-dj), 'composed literal carry')
    b0 = Pj*pow(dj,-1,aj) % aj
    t = (1-b0)*pow(aj,-1,64) % 64
    b = b0+aj*(t+64)
    A = (dj*b-Pj)//aj
    require(A > 0 and aj*A+Pj == dj*b and b % 64 == 1,
            'one positive integer supplies all phase guards')
    word = (U*3+(0,))*j
    native = path(4*A,word)
    require(native[-1] == 4*b, 'complete literal repeated path')
    current = A
    boundaries = [A]
    for i in range(j):
        data = phase(current)
        require((data['r'],data['s']) == (3,1), 'maximal phase lengths')
        require(data['C'] > current, 'strictly expanding phase')
        require(data['terminal'] == (i == j-1), 'only final raw terminal')
        current = data['C']
        boundaries.append(current)
    require(current == b, 'exact final top')
    budget = v2(D*A+c)
    require(budget == 19*j+1, 'fixed negative-centre repeat budget')
    for i,current in enumerate(boundaries):
        require(v2(D*current+c) == 19*(j-i)+1, 'every repeat spends nineteen')
    require(exit_clock(A,j) == 4*j, 'finite terminal propagation repair')
    if j >= 2:
        cap = j-1
        require(exit_clock(A,cap) is None, 'bounded propagation misses the source')
        require(patched_rank(A,cap) == (0,0), 'missed source rank')
        require(patched_rank(g(A),cap) == (boundaries[1],3),
                'first U edge remains the exact failure')
    return dict(j=j,A=A,b=b,native_clock=19*j,macro_clock=4*j,
                initial_repeat_budget=budget,boundaries=boundaries,path=native)


def uncovered(j):
    # A has exactly three U moves, then one halving, and the renewed top
    # C again admits U. The whole phase expands by 531441/524288.
    modulus = 17*128
    t0 = 575*pow(81**3, -1, modulus) % modulus
    t = t0+modulus*j
    require(t > 0 and t % 2 == 1, 'positive odd phase cofactor')
    A = (64**3*t-65)//17
    C = (81**3*t-65)//34
    require(17*A+65 == 64**3*t and 34*C+65 == 81**3*t,
            'same-source arithmetic progression')
    data = phase(A)
    require((data['r'],data['s'],data['C']) == (3,1,C), 'exact phase lengths')
    require(C > A and C % 64 == 15, 'expanding renewal to an enabled source')
    word = U*3+(0,)
    native = path(4*A,word)
    require(native[-1] == 4*C, 'literal expanding composition')
    first = g(A)
    require(rank(A) == (0,0) and rank(first) == (C,3),
            'exact omitted first U edge')
    require(rank(2*A) == (A,1), 'incoming halving comparison')
    # A naive repair setting rank(A)=(C,4) moves the failure to 2*A->A.
    require((A,1) < (C,4), 'unpaid naive incoming-edge repair')
    return dict(j=j,t=t,A=A,C=C,phase=data,path=native,
                first_g=first, source_rank=rank(A),target_rank=rank(first),
                incoming_halving_source=2*A,incoming_source_rank=rank(2*A))


def verify():
    half_count = 0
    g_count = 0
    for A in range(1,10001):
        if A % 2 == 0:
            require(rank(A) > rank(A//2), ('halving payment',A))
            half_count += 1
        if run_length(A):
            data = phase(A)
            require(path(4*A,U)[-1] == 4*g(A), 'native U guard and endpoint')
            if data['terminal'] or data['contracting']:
                require(rank(A) > rank(g(A)), ('guarded U payment',A,data))
                P,ell = rank(A)
                lifted = [(P,6*ell-i) for i in range(6)]
                target_P,target_ell = rank(g(A))
                lifted.append((target_P,6*target_ell))
                require(all(lifted[i] > lifted[i+1] for i in range(6)),
                        'finite-control lift pays every interior native edge')
                g_count += 1
            else:
                require(rank(A) == (0,0), 'uncovered source remains visible')
    witnesses = [uncovered(j) for j in (0,1,2,17,256)]
    for w in witnesses:
        # All remaining U and E edges of this phase are paid. The exact
        # failure is its first U edge, not a lost interior divisibility guard.
        tops = [w['A']]
        for _ in range(3):
            tops.append(g(tops[-1]))
        tops.append(tops[-1]//2)
        require([rank(tops[i]) > rank(tops[i+1]) for i in range(4)]
                == [False,True,True,True], 'precise payment boundary')
        w['tops'] = tops
        w['ranks'] = [rank(A) for A in tops]
    # The first arithmetic-progression witness escapes at its next U phase.
    # A two-phase terminal patch really repairs it and its incoming halving.
    first = witnesses[0]
    require(exit_clock(first['A'],2) == 5, 'two-phase repair succeeds')
    require(patched_rank(2*first['A'],2) > patched_rank(first['A'],2)
            > patched_rank(g(first['A']),2), 'incoming and outgoing repaired')
    propagated_checks = 0
    for cap in (1,2,3):
        for A in range(1,10001):
            if A % 2 == 0:
                require(patched_rank(A,cap) > patched_rank(A//2,cap),
                        ('patched halving payment',A,cap))
                propagated_checks += 1
            if run_length(A):
                data = phase(A)
                if (exit_clock(A,cap) is not None or data['terminal']
                        or data['contracting']):
                    require(patched_rank(A,cap) > patched_rank(g(A),cap),
                            ('patched U payment',A,cap))
                    propagated_checks += 1
    repeat_families = [repeated_expansion(j) for j in (1,2,3,8,32,64)]
    report = dict(halving_checks=half_count,guarded_U_checks=g_count,
                  uncovered_progression=witnesses,
                  propagated_payment_checks=propagated_checks,
                  repeat_families=repeat_families,
                  standing='Proved guarded partial comparison; full edge coverage open')
    return report
