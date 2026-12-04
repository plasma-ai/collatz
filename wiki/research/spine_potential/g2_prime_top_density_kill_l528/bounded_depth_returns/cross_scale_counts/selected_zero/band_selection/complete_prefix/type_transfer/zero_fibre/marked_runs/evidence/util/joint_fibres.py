"Exact first tests of count-normalized mixed cylinders and root charges.\n\nThis is a finite CRT construction and identity check, not an orbit census.\nNo claim of uniform P5 or fixed-source H2 exclusion is made."

import os


def need(ok, message):
    if not ok:
        raise AssertionError(message)


from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path

HERE = Path(os.environ["P5_MARKED_RUN_OUTPUT"])
I_LENGTH = Q(1, 11)


def affine(word):
    """h_word(u)=(3**K*u-A)/2**J, in forward word order."""
    J = K = A = 0
    for d in word:
        A = 3**d * A + (2**J if d == 3 else 0)
        J += d + 1
        K += d
    return (J, K, A)


def guarded_terminal(u):
    return u >= 1 and u % 4 != 1


def replay(word, u, gamma):
    """Keep the actual integer branches and the real interval throughout."""
    initial_u, initial_gamma = (u, gamma)
    rho = Q(1)
    for d in word:
        need(0 <= gamma <= I_LENGTH, "0 <= gamma <= I_LENGTH")
        if d == 2:
            need(u % 8 == 0, "u % 8 == 0")
            need(gamma <= Q(8, 99), "gamma <= Q(8, 99)")
            u = 9 * u // 8
            gamma *= Q(9, 8)
            rho *= Q(9, 8)
        else:
            need(u % 16 == 3, "u % 16 == 3")
            need(gamma >= Q(1, 27), "gamma >= Q(1, 27)")
            u = (27 * u - 1) // 16
            gamma = (27 * gamma - 1) / 16
            rho *= Q(27, 16)
        need(u >= 1, "u >= 1")
        need(0 <= gamma <= I_LENGTH, "0 <= gamma <= I_LENGTH")
        need(
            u - gamma == rho * (initial_u - initial_gamma),
            "u - gamma == rho * (initial_u - initial_gamma)",
        )
    return (u, gamma)


def count_residue(M, r, modulus):
    """Count literal integers in [1,M], including the r=0 case."""
    return (M - r) // modulus - -r // modulus


def exact_prefix_count(n, M):
    count = 0
    roots = []
    for word in product((2, 3), repeat=n):
        J, K, A = affine(word)
        modulus = 2 ** (J + 2)
        for e in (0, 2, 3):
            r = (A + 2**J * e) * pow(3**K, -1, modulus) % modulus
            count += count_residue(M, r, modulus)
            first = r or modulus
            for root in range(first, M + 1, modulus):
                roots.append(dict(root=root, word=word, terminal_residue=e))
    need(
        len(roots) == count == len({row["root"] for row in roots}),
        "len(roots) == count == len({row['root'] for row in roots})",
    )
    return (count, roots)


def mixed_cylinders():
    rows = []
    checked_words = checked_points = 0
    for n in range(1, 10):
        full_volume = Q(0)
        terminal_volume = Q(0)
        inverse_lengths = Q(0)
        binary_density = Q(0)
        by_M = {31: [0, Q(0)], 4096: [0, Q(0)], 2**20: [0, Q(0)]}
        for word in product((2, 3), repeat=n):
            J, K, A = affine(word)
            contraction = Q(2**J, 3**K)
            lo, hi = (Q(A, 3**K), Q(A, 3**K) + contraction * I_LENGTH)
            need(0 <= lo <= hi <= I_LENGTH, "0 <= lo <= hi <= I_LENGTH")
            need(hi - lo == contraction * I_LENGTH, "hi - lo == contraction * I_LENGTH")
            full_volume += (hi - lo) / 2**J
            terminal_volume += Q(3, 4) * (hi - lo) / 2**J
            inverse_lengths += contraction
            binary_density += Q(1, 2**J)
            q_pad = 2 ** (J + 3)
            root = A * pow(3**K, -1, q_pad) % q_pad
            root = root or q_pad
            for gamma_end in (Q(0), Q(1, 22), I_LENGTH):
                gamma_start = lo + contraction * gamma_end
                end_u, actual_gamma_end = replay(word, root, gamma_start)
                need(
                    end_u % 8 == 0 and guarded_terminal(end_u),
                    "end_u % 8 == 0 and guarded_terminal(end_u)",
                )
                need(actual_gamma_end == gamma_end, "actual_gamma_end == gamma_end")
                need(root - gamma_start > 0, "root - gamma_start > 0")
                checked_points += 1
            modulus = 2 ** (J + 2)
            residues = tuple(((A + 2**J * e) * pow(3**K, -1, modulus) % modulus for e in (0, 2, 3)))
            need(len(set(residues)) == 3, "len(set(residues)) == 3")
            for M, pair in by_M.items():
                count = sum((count_residue(M, r, modulus) for r in residues))
                need(
                    abs(Q(count) - Q(3 * M, 4 * 2**J)) < 3,
                    "abs(Q(count) - Q(3 * M, 4 * 2 ** J)) < 3",
                )
                mass = count * (hi - lo)
                need(mass / contraction == Q(count, 11), "mass / contraction == Q(count, 11)")
                pair[0] += count
                pair[1] += mass
            checked_words += 1
        need(full_volume == Q(1, 11) * Q(4, 27) ** n, "full_volume == Q(1, 11) * Q(4, 27) ** n")
        need(
            terminal_volume == Q(3, 44) * Q(4, 27) ** n,
            "terminal_volume == Q(3, 44) * Q(4, 27) ** n",
        )
        need(inverse_lengths == Q(40, 27) ** n, "inverse_lengths == Q(40, 27) ** n")
        need(binary_density == Q(3, 16) ** n, "binary_density == Q(3, 16) ** n")
        samples = []
        for M, (count, mass) in by_M.items():
            main_count = Q(3 * M, 4) * Q(3, 16) ** n
            main_mass = Q(3 * M, 44) * Q(4, 27) ** n
            need(abs(Q(count) - main_count) < 3 * 2**n, "abs(Q(count) - main_count) < 3 * 2 ** n")
            need(
                abs(mass - main_mass) < Q(3, 11) * Q(40, 27) ** n,
                "abs(mass - main_mass) < Q(3, 11) * Q(40, 27) ** n",
            )
            samples.append(
                dict(
                    M=M,
                    literal_count=count,
                    mixed_mass=str(mass),
                    count_main=str(main_count),
                    mass_main=str(main_mass),
                )
            )
        rows.append(
            dict(
                blocks=n,
                full_volume=str(full_volume),
                terminal_guarded_volume=str(terminal_volume),
                sum_fibre_contractions=str(inverse_lengths),
                samples=samples,
            )
        )
    spurious = []
    for r in (1, 2, 5, 13, 34):
        u, gamma = (16**r, Q(16, 27) ** r / 22)
        initial = u
        for j in range(r):
            need(u % 16 == 0, "u % 16 == 0")
            need(0 < gamma < I_LENGTH, "0 < gamma < I_LENGTH")
            u = 27 * u // 16
            gamma *= Q(27, 16)
        need(gamma == Q(1, 22), "gamma == Q(1, 22)")
        spurious.append(
            dict(
                length=r,
                ordinary_start=initial,
                final_integer=u,
                final_gap=str(gamma),
                actual_three_guard=False,
            )
        )
    a, p = (1496361244528650920, 2286524905468081880)
    ua, up = ((a + 4) // 36, (p + 4) // 36)
    need(a - p == 36 * (ua - up), "a - p == 36 * (ua - up)")
    need((ua - up) % (4 * 3**7) == 0 and ua != up, "(ua - up) % (4 * 3 ** 7) == 0 and ua != up")
    signed_tests = []
    for n, M in ((1, 56), (2, 19)):
        count, roots = exact_prefix_count(n, M)
        main = Q(3 * M, 4) * Q(3, 16) ** n
        discrepancy = count - main
        need(discrepancy > 0, "discrepancy > 0")
        signed_tests.append(
            dict(
                blocks=n,
                M=M,
                literal_count=count,
                main=str(main),
                signed_discrepancy=str(discrepancy),
                roots=roots,
            )
        )
    need(signed_tests[1]["literal_count"] == 1, "signed_tests[1]['literal_count'] == 1")
    need(
        signed_tests[1]["signed_discrepancy"] == "511/1024",
        "signed_tests[1]['signed_discrepancy'] == '511/1024'",
    )
    J, K, A = affine((3, 2))
    gamma_a = Q(A, 3**K)
    gamma_p = gamma_a + Q(2**J, 3**K) / 22
    shadow_a, shadow_p = (19 - gamma_a, 19 - gamma_p)
    need(shadow_a - shadow_p == Q(64, 2673), "shadow_a - shadow_p == Q(64, 2673)")
    need(
        shadow_a - shadow_p + gamma_a - gamma_p == 0, "shadow_a - shadow_p + gamma_a - gamma_p == 0"
    )
    replay((3, 2), 19, gamma_a)
    replay((3, 2), 19, gamma_p)
    return dict(
        checked_words=checked_words,
        checked_real_lifts=checked_points,
        cylinders=rows,
        arbitrarily_long_spurious_model=spurious,
        native_nonzero_edge=[a, p, ua, up],
        nonpositive_signed_discrepancy_failures=signed_tests,
        shadow_zero_correction=dict(
            ordinary_integer=19,
            word=[3, 2],
            gamma_a=str(gamma_a),
            gamma_p=str(gamma_p),
            uncorrected_shadow_difference=str(shadow_a - shadow_p),
            corrected_integer_difference=0,
        ),
    )


def v2(n):
    need(n > 0, "n > 0")
    return (n & -n).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def pd_horizon(x):
    z = x + 1
    d = v2(z)

    def tail_safe(h):
        return z**3 * 27**h < 2 ** (3 * d + 5 * h)

    low, high = (0, 1)
    while not tail_safe(high):
        high *= 2
    while high - low > 1:
        mid = (low + high) // 2
        if tail_safe(mid):
            high = mid
        else:
            low = mid
    return high


def verify_pd(x):
    """L4954's complete finite test, separate from the symbolic tail proof."""
    horizon, bound = (pd_horizon(x), 3 * v2(x + 1))
    y = x
    seen = set()
    for s in range(horizon):
        need(3 * v2(y + 1) - 2 * s <= bound, "3 * v2(y + 1) - 2 * s <= bound")
        if y in seen:
            return dict(horizon=horizon, checked_steps=s + 1, periodic_tail=True)
        seen.add(y)
        y = T(y)
    return dict(horizon=horizon, checked_steps=horizon, periodic_tail=False)


def rooted_small_charge():
    rows = []
    for r in (1, 2, 3, 8, 21, 55):
        m = 6 * r + 3
        q = 2 ** (m + 1)
        t = (14 + 2**m) * pow(3 ** (2 * r + 1), -1, q) % q
        need(t % 4 == 2 and t > 0, "t % 4 == 2 and t > 0")
        z0 = 8**r * t - 4
        p = 9**r * t - 4
        k = (3 * p - 2) // 2**m
        need(3 * p - 2 == 2**m * k and k % 2 == 1, "3 * p - 2 == 2 ** m * k and k % 2 == 1")
        need(k > 0 and k + 1 <= 2 * 3 ** (2 * r + 1), "k > 0 and k + 1 <= 2 * 3 ** (2 * r + 1)")
        need((k + 1) ** 3 <= 2 ** (2 * m + 3), "(k + 1) ** 3 <= 2 ** (2 * m + 3)")
        z, A, B = (z0, Q(1), Q(0))
        anchor_tests = []
        reciprocal_sum = Q(0)
        for i in range(r):
            expected_z = 9**i * 8 ** (r - i) * t - 4
            need(z == expected_z and v2(z) == 2, "z == expected_z and v2(z) == 2")
            anchor_tests.append(verify_pd(z - 1))
            for odd in (True, True, False):
                x = z - 1
                need(bool(x % 2) == odd, "bool(x % 2) == odd")
                old_z, old_A, old_B = (z, A, B)
                if odd:
                    z = 3 * z // 2
                    A *= Q(2, 3)
                    need(B == old_B, "B == old_B")
                else:
                    reciprocal_sum += Q(1, z)
                    B += A
                    z = (z + 1) // 2
                    A *= 2
                    need(
                        (z0 + B) / (z0 + old_B) == 1 + Q(1, old_z),
                        "(z0 + B) / (z0 + old_B) == 1 + Q(1, old_z)",
                    )
                need(A * z == z0 + B, "A * z == z0 + B")
            need(z > expected_z, "z > expected_z")
        need(z == p and v2(p) == 1, "z == p and v2(p) == 1")
        need(A == Q(8, 9) ** r and B == 4 * (1 - A), "A == Q(8, 9) ** r and B == 4 * (1 - A)")
        need(reciprocal_sum < Q(4, z0), "reciprocal_sum < Q(4, z0)")
        need(0 < B / z0 < Q(4, z0), "0 < B / z0 < Q(4, z0)")
        anchor_tests.append(verify_pd(p - 1))
        need(len(anchor_tests) == r + 1, "len(anchor_tests) == r + 1")
        W = ((1, 0), (0, 0))
        need(
            W[0][0] * W[1][1] - W[0][1] * W[1][0] == 0, "W[0][0] * W[1][1] - W[0][1] * W[1][0] == 0"
        )
        need(sum(map(sum, W)) == 1, "sum(map(sum, W)) == 1")
        selected_pairs = (r + 1) * r
        x = p - 1
        for s in range(1, m + 1):
            x = T(x)
            if s < m:
                need(v2(x + 1) == 0, "v2(x + 1) == 0")
        need(x == k, "x == k")
        rows.append(
            dict(
                blocks=r,
                cooling_depth=m,
                t=t,
                original_source=z0 - 1,
                final_checkpoint=p - 1,
                tail_value=k,
                distinct_pd_checkpoints=r + 1,
                maximum_pd_depth=2,
                singleton_conditional_covariance=0,
                retained_selected_ordered_pairs=selected_pairs,
                inverse_multiplier=str(A),
                actual_deposit=str(B),
                relative_increment=str(B / z0),
                log_increment_strict_upper_bound=str(Q(4, z0)),
                reciprocal_sum_below_bound=True,
                reciprocal_sum_numerator_bits=reciprocal_sum.numerator.bit_length(),
                reciprocal_sum_denominator_bits=reciprocal_sum.denominator.bit_length(),
                largest_pd_horizon=max((a["horizon"] for a in anchor_tests)),
                total_pd_steps_checked=sum((a["checked_steps"] for a in anchor_tests)),
            )
        )
    return dict(
        family=rows,
        scope="Each finite segment keeps one ordinary source; that source varies with r. This refutes a source-independent positive charge, not L4954's per-source bound.",
    )


def controls():
    for n in (1, 2, 10, 100):
        need(Q(8, 9) ** n * I_LENGTH > 0, "Q(8, 9) ** n * I_LENGTH > 0")
        x = 5
        for _ in range(n):
            for expected in (7, 10, 5):
                x = (3 * x - 1) // 2 if x % 2 else x // 2
                need(x == expected, "x == expected")
    for cycle in ((1, 3, 8, 4, 2), (13, 33, 83, 208, 104, 52, 26)):
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            need(
                (5 * x + 1) // 2 == y if x % 2 else x // 2 == y,
                "(5 * x + 1) // 2 == y if x % 2 else x // 2 == y",
            )
    return dict(
        signed_cycle=[5, 7, 10],
        ternary_joint_volume_ratio=str(Q(1, 9) + Q(1, 27)),
        quinary_joint_volume_ratio=str(Q(1, 25) + Q(1, 125)),
        quinary_pd_tail_ratio=str(Q(125, 32)),
        warning="Neither shrinking joint volume nor a finite source-varying family excludes an orbit.",
    )


def main():
    result = dict(mixed=mixed_cylinders(), rooted=rooted_small_charge(), controls=controls())
    (HERE / "joint_fibres.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            dict(
                checked_words=result["mixed"]["checked_words"],
                checked_real_lifts=result["mixed"]["checked_real_lifts"],
                rooted_families=[
                    {
                        k: row[k]
                        for k in (
                            "blocks",
                            "distinct_pd_checkpoints",
                            "largest_pd_horizon",
                            "total_pd_steps_checked",
                        )
                    }
                    for row in result["rooted"]["family"]
                ],
                controls=result["controls"],
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
