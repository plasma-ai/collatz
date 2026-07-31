#!/usr/bin/env python3
"""Constructed k=2 whole-history witnesses at V=5 and V=7 on the
zero-prelude Mersenne family (COROLLARY C mechanism, executed beyond the
corpus's V=1 instance).

Pipeline per V:
  D = ceil((V+7)/3); word w = (1^D 0)^3 of length H = 3(D+1);
  q = the unique odd residue mod 2^H whose y = (9^q-1)/8 orbit realizes w
      (L600 THEOREM 1's q, found by brute force over odd q < 2^H);
  n = 2^{2q} - 1;  full-orbit verification via orbitlib.analyze:
      compliant prefix must contain >= 2 post-tape pd anchors at threshold V.
If a member is hijacked, try q + t*2^H (all realize the word)."""

import sys, time
sys.set_int_max_str_digits(100000)
from orbitlib import analyze

def word_of(y, H):
    w = []
    for _ in range(H):
        if y & 1:
            w.append(1); y = (3 * y + 1) // 2
        else:
            w.append(0); y //= 2
    return w

def find_q(D, m_blocks=3):
    H = m_blocks * (D + 1)
    target = (([1] * D) + [0]) * m_blocks
    mod = 1 << (H + 5)
    for q in range(1, 1 << H, 2):
        y = (pow(9, q, mod << 3) - 1) // 8 % mod
        if word_of(y, H) == target:
            return q, H
    raise RuntimeError("no q found")

def attempt(V, max_tries=6):
    D = -(-(V + 7) // 3)
    q0, H = find_q(D)
    print(f"V={V}: D={D}, H={H}, q0={q0} (unique odd class mod 2^{H})")
    for t in range(max_tries):
        q = q0 + t * (1 << H)
        n = (1 << (2 * q)) - 1
        t0 = time.time()
        st = analyze(n, V=V, max_steps=60_000_000)
        el = time.time() - t0
        cp = st["compliant_prefix"]
        post = st["post_tape_in_prefix"]
        pre = st["pre_tape_in_prefix"]
        pdl = st["pd_list"]
        head = " ".join(f"(r={A['r']},d={A['d']},Q={A['Q']})" for A in pdl[:5])
        print(f"  q={q}: n=2^{2*q}-1 ({2*q} bits) conv@{st['conv_clock']} "
              f"[{el:.1f}s]\n    compliant prefix={cp} pre={pre} post={post}"
              f"  first pd anchors: {head}")
        # verify designed window: anchors at clocks 2q+3 + i*(D+1), depth D
        des = [A for A in st["anchors"]
               if A["r"] in (2*q+3, 2*q+3+(D+1), 2*q+3+2*(D+1))]
        print(f"    designed anchors: " + " ".join(
            f"(r-2q={A['r']-2*q},d={A['d']},pd={A['pd']},Q={A['Q']})" for A in des))
        if post >= 2:
            print(f"  ==> CONSTRUCTED k={post} whole-history witness at V={V}"
                  f"  (seed 2^{2*q}-1)")
            return True
        print("    (hijacked or link failed; trying next class member)")
    return False

if __name__ == "__main__":
    for V in (5, 7):
        ok = attempt(V)
        print(f"V={V} construction: {'SUCCESS' if ok else 'FAILED in tries'}\n")
