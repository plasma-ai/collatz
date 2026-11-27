"""Finite tests of state-conditioned fairness, including the periodic case.

Integer checks test the finite-state interfaces. Entropy values are diagnostic
floating-point summaries, not proof certificates.
"""

from collections import Counter
import json
import math

from runtime import P


def debruijn(order):
    # Euler circuit of the binary (order-1)-block graph.
    remaining = [0] * (1 << (order - 1))
    stack = [(0, None)]
    tour = []
    mask = (1 << (order - 1)) - 1
    while stack:
        vertex, bit = stack[-1]
        if remaining[vertex] < 2:
            b = remaining[vertex]
            remaining[vertex] += 1
            stack.append((((vertex << 1) | b) & mask, b))
        else:
            stack.pop()
            if bit is not None:
                tour.append(bit)
    word = list(reversed(tour))
    counts = Counter(
        tuple(word[(i + j) % len(word)] for j in range(order)) for i in range(len(word))
    )
    if len(counts) != 1 << order or set(counts.values()) != {1}:
        raise RuntimeError('not an exact de Bruijn cycle')
    return word


automata = {
    'period_two_clock': [[1, 1], [0, 0]],
    'parity_of_ones': [[0, 1], [1, 0]],
    'last_bit': [[0, 1], [0, 1]],
    'binary_mod_three': [[0, 1], [2, 0], [1, 2]],
    'binary_mod_five': [[0, 1], [2, 3], [4, 0], [1, 2], [3, 4]],
}


def labelled_cycle(T, word):
    start = 0
    seen = {}
    states = []
    while start not in seen:
        seen[start] = len(states)
        states.append(start)
        for b in word:
            start = T[start][b]
    start = states[seen[start]]
    copies = len(states) - seen[start]
    q = start
    labels = []
    for _ in range(copies):
        for b in word:
            labels.append((q, b))
            q = T[q][b]
    if q != start:
        raise RuntimeError('labelled sequence not closed')
    return labels


records = []
for order in (4, 8, 12):
    word = debruijn(order)
    for name, T in automata.items():
        labels = labelled_cycle(T, word)
        n = len(labels)
        incoming = Counter(T[q][b] for q, b in labels)
        outgoing = Counter(q for q, b in labels)
        if incoming != outgoing:
            raise RuntimeError('stationarity mismatch')
        J = 2
        joint = Counter(
            (labels[i][0], tuple(labels[(i + j) % n][1] for j in range(J)))
            for i in range(n)
        )
        bits = Counter()
        for (q, w), count in joint.items():
            bits[w] += count
        if set(bits.values()) != {n // (1 << J)} or len(bits) != 1 << J:
            raise RuntimeError('bit marginal is not exactly uniform')
        conditional_entropy = -sum(
            count / n * math.log2(count / outgoing[q])
            for (q, w), count in joint.items()
        )
        total_variation = (
            sum(
                abs(count / n - outgoing[q] / n / (1 << J))
                for q in outgoing
                for w in bits
                for count in [joint[q, w]]
            )
            / 2
        )
        records.append(
            dict(
                order=order,
                automaton=name,
                cycle_length=n,
                joint_counts=[
                    dict(state=q, word=w, count=count)
                    for (q, w), count in sorted(joint.items())
                ],
                diagnostic_mutual_information=J - conditional_entropy,
                diagnostic_entropy_upper_bound=J * math.log2(len(T)) / (order - J + 1),
                diagnostic_total_variation=total_variation,
            )
        )

# Exact counterexample to replacing all fixed block tests by one-bit balance.
weak = labelled_cycle(automata['period_two_clock'], [0, 1])
if Counter(weak) != {(0, 0): 1, (1, 1): 1}:
    raise RuntimeError('weaker-premise witness mismatch')

out = dict(
    exact_cycle_count=len(records),
    maximum_debruijn_order=12,
    weak_premise_counterexample=dict(
        word=[0, 1],
        labels=weak,
        message='Balanced digits, but the clock state predicts the next bit exactly.',
    ),
    records=records,
    scope='Exact cyclic block marginals and labelled-path identities; entropy is diagnostic and the uniform-rate theorem remains an author proof.',
)
(P / 'phase_checks.json').write_text(json.dumps(out, indent=2) + '\n')
print(
    json.dumps(
        dict(
            exact_cycle_count=len(records),
            largest_order_diagnostics=[
                {
                    k: r[k]
                    for k in (
                        'automaton',
                        'diagnostic_mutual_information',
                        'diagnostic_total_variation',
                    )
                }
                for r in records
                if r['order'] == 12
            ],
            weak_premise_counterexample=out['weak_premise_counterexample'],
        ),
        indent=2,
    )
)
