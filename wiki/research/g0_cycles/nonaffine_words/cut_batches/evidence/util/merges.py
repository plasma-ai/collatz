"""Pair desubstitution (e,f) -> (e+f-r), with its exact integer test."""

from fractions import Fraction as F

from .cuts import arc, candidate, carry, controls, determinant, need, phases


def main():
    report = {}
    checks = 0
    for name, m, d, w in controls:
        xs = phases(w, m, d)
        k = len(w)
        integer_source = all(x.denominator == 1 for x in xs)
        data = {"tests": 0, "positive_integer": []}
        if k > 1:
            for i in range(k):
                v = arc(w, i, k)
                e, f = v[:2]
                for r in range(e + f):
                    new = (e + f - r,) + v[2:]
                    dt = determinant(new, m)
                    z = F(d * carry(new, m), dt)
                    phase = xs[(i + 1) % k]
                    h = (m - 2**r) * phase + d
                    factor = F(m ** (k - 2) * 2**e, 2**r * dt)
                    need(z == xs[i] - factor * h, ("merge formula", name, i, r))
                    recovered = (2**r * dt * z + d*m**(k-2)*(m - 2**r + 2**e)) / determinant(w, m)
                    need(recovered == xs[i], ("merge inverse", name, i, r))
                    need(2**r * dt == determinant(w, m) + (m - 2**r) * m ** (k - 1),
                         ("determinant formula", name, i, r))
                    if integer_source:
                        need((z.denominator == 1) == (int(h) % abs(dt) == 0),
                             ("merge full cancellation", name, i, r))
                    data["tests"] += 1
                    checks += 1
                    result = candidate(new, m, d)
                    if result["integer"] and result["positive"]:
                        data["positive_integer"].append(dict(result, cut=i, removed_bits=r,
                                                             donor_phase=str(phase), determinant=dt))
        report[name] = data
        nonconstant = [x for x in data["positive_integer"] if x["nonconstant"]]
        print(name, "tests", data["tests"], "positive_integer", len(data["positive_integer"]),
              "nonconstant", len(nonconstant))
        for row in nonconstant:
            print(" ", row)
    # A whole-word simultaneous operation succeeds on the prime control even
    # though none of the admissible single pair operations succeeds there.
    need(not report["prime_native"]["positive_integer"], "prime one-step obstruction")
    d = 13 * 186793
    batch_word = (1,) * 12 + (2, 3, 7)
    trace = [candidate(batch_word, 3, d)]
    for _ in range(9):
        need(batch_word[:2] == (1, 1), "nine leading merges")
        batch_word = (batch_word[0] + batch_word[1] - 1,) + batch_word[2:]
        trace.append(candidate(batch_word, 3, d))
    need(batch_word == (1, 1, 1, 2, 3, 7), batch_word)
    batch_word = batch_word[:-2] + (batch_word[-2] + batch_word[-1] - 7,)
    simultaneous = candidate(batch_word, 3, d)
    trace.append(simultaneous)
    need(not trace[1]["integer"], "the batch has no first integer merge")
    need(simultaneous["integer"] and simultaneous["positive"] and simultaneous["period"] == 5,
         simultaneous)
    report["simultaneous_prime_target"] = simultaneous
    report["simultaneous_prime_trace"] = trace
    report["identity_checks"] = checks
    print("identity_checks", checks)
    return report
