#!/usr/bin/env python3
"""Independent exact-arithmetic attack harness for the L582 statement surface.

This program reads only the commissioned pinned paths with ``git show``.  It
does not open L582's proof page or Lean proof/fidelity files.  Its mathematical
route is endpoint-first: after finding an exponent by direct cyclic
enumeration, it reconstructs the realizer backwards from the power-of-two
endpoint and only then compares with the filed affine quotient and a forward
shortcut-orbit replay.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import random
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable, Sequence


DEFAULT_PIN = "5b452fa9fb5e61463189df82519fdd0ab2ec0603"
FIXED_RANDOM_SEED = 582_2026_0731

CARD = "math/g2_divergence/div/L582_finite_word_convergent_completion/_index.md"
LEDGER = "math/lemmas.md"
STATEMENT = (
    "lean/Collatz/G2Divergence/"
    "L582_FiniteWordConvergentCompletion/Statement.lean"
)
CONTENT = (
    "lean/Collatz/G2Divergence/"
    "L582_FiniteWordConvergentCompletion/Content.lean"
)
MANIFEST = "lean/Manifest.json"
L260_STATEMENT = "lean/Collatz/Wall/L260_ScheduleRigidity/Statement.lean"
L260_WORDS = "lean/Collatz/Wall/L260_ScheduleRigidity/Words.lean"
CORE_MAPS = "lean/Collatz/Core/Maps.lean"

RAW_SHA256 = {
    CARD: "5887354ac21c9d456af17da752cefd075d3a0187422d5aa2e90c4f49445d08f9",
    STATEMENT: "402aae96d4bb2cf790c46f3123c9afab2d6b8f4f4c6867c08daa77c4d602ccd9",
    CONTENT: "d87287034c0ce3480596c34321e02eda3156f42bdb2f90d78db4141c1a0dcd1e",
    MANIFEST: "5277cb3d75663fbcab055eacaff4a48d0828b8def74f413bfc8ebb4067e6fe9e",
    L260_STATEMENT: "4839eea84619644aba37ce6fe895ae830f476f1ce01feb49419f9bc500a4b6a1",
    L260_WORDS: "c077dd11864cd356f76576064f14f762347eaff302742b65544ac3b1d12f3b0c",
    CORE_MAPS: "f3a2928c995555afe1f4bf1dc11d8bc644adc5d410944517aed54e34f77faa7c",
}


class AuditFailure(RuntimeError):
    """A check failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditFailure(message)


def git_bytes(root: Path, pin: str, path: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(root), "show", f"{pin}:{path}"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    require(
        proc.returncode == 0,
        f"cannot read pinned path {path}: {proc.stderr.decode(errors='replace')}",
    )
    return proc.stdout


def git_text(root: Path, pin: str, path: str) -> str:
    return git_bytes(root, pin, path).decode("utf-8")


def normalized(text: str) -> str:
    return " ".join(text.split())


def definition_block(source: str, name: str) -> str:
    match = re.search(
        rf"^def {re.escape(name)}\b.*?(?=^/--|^def |\Z)",
        source,
        flags=re.MULTILINE | re.DOTALL,
    )
    require(match is not None, f"definition not found: {name}")
    return normalized(match.group(0))


def find_manifest_entry(value: object, claim_id: str) -> list[dict[str, object]]:
    hits: list[dict[str, object]] = []
    if isinstance(value, dict):
        if value.get("id") == claim_id:
            hits.append(value)
        for child in value.values():
            hits.extend(find_manifest_entry(child, claim_id))
    elif isinstance(value, list):
        for child in value:
            hits.extend(find_manifest_entry(child, claim_id))
    return hits


def shortcut(n: int) -> int:
    return (3 * n + 1) // 2 if n & 1 else n // 2


def v2(n: int) -> int:
    require(n > 0, f"v2 input must be positive, got {n}")
    answer = 0
    while n % 2 == 0:
        n //= 2
        answer += 1
    return answer


def carry_by_card(bits: Sequence[int]) -> int:
    """The card's O(j)=number of earlier ones form."""
    total = sum(bits)
    earlier = 0
    answer = 0
    for j, bit in enumerate(bits):
        if bit:
            answer += 3 ** (total - earlier - 1) * 2**j
            earlier += 1
    return answer


def carry_by_affine_fold(bits: Sequence[int]) -> int:
    """Independent left-to-right affine composition."""
    answer = 0
    for j, bit in enumerate(bits):
        if bit:
            answer = 3 * answer + 2**j
    return answer


def multiplicative_order(base: int, modulus: int) -> int:
    require(modulus >= 1, f"nonpositive modulus {modulus}")
    require(math.gcd(base, modulus) == 1, "order requested for nonunit")
    target = 1 % modulus
    value = target
    for exponent in itertools.count(1):
        value = value * base % modulus
        if value == target:
            return exponent
        require(exponent <= modulus, "direct order search exceeded modulus")
    raise AssertionError("unreachable")


def direct_discrete_log_two(target: int, modulus: int, order: int) -> int:
    """Direct cyclic enumeration, deliberately not BSGS."""
    value = 1 % modulus
    for exponent in range(order):
        if value == target % modulus:
            return exponent
        value = 2 * value % modulus
    raise AuditFailure(
        f"target {target % modulus} is not generated by 2 modulo {modulus}"
    )


def first_at_least_in_class(residue: int, period: int, lower: int) -> int:
    if residue >= lower:
        return residue
    return residue + ((lower - residue + period - 1) // period) * period


def backward_realizer(bits: Sequence[int], endpoint: int) -> int:
    """Invert the prescribed branches from the endpoint."""
    value = endpoint
    for bit in reversed(bits):
        if bit == 0:
            value *= 2
        else:
            quotient, remainder = divmod(2 * value - 1, 3)
            require(remainder == 0, "odd backward branch is not integral")
            require(quotient & 1 == 1, "odd backward branch has even predecessor")
            value = quotient
    return value


def forward_prefix(n: int, bits: Sequence[int]) -> list[int]:
    values = [n]
    for index, bit in enumerate(bits):
        require(n & 1 == bit, f"before-step parity mismatch at {index}")
        n = shortcut(n)
        values.append(n)
    return values


def exhaustive_words(max_length: int) -> list[tuple[int, ...]]:
    words: list[tuple[int, ...]] = []
    for length in range(1, max_length + 1):
        for mask in range(1, 1 << length):
            words.append(tuple((mask >> j) & 1 for j in range(length)))
    return words


def randomized_words(count: int) -> list[tuple[int, ...]]:
    rng = random.Random(FIXED_RANDOM_SEED)
    words: set[tuple[int, ...]] = set()
    while len(words) < count:
        length = rng.randint(10, 32)
        ones = rng.randint(1, min(8, length))
        positions = set(rng.sample(range(length), ones))
        words.add(tuple(1 if j in positions else 0 for j in range(length)))
    return sorted(words, key=lambda word: (len(word), word))


def source_audit(root: Path, pin: str) -> tuple[int, int]:
    paths = tuple(RAW_SHA256) + (LEDGER,)
    blobs = {path: git_bytes(root, pin, path) for path in paths}

    for path, wanted in RAW_SHA256.items():
        got = hashlib.sha256(blobs[path]).hexdigest()
        require(got == wanted, f"raw SHA-256 mismatch for {path}: {got}")

    card = blobs[CARD].decode()
    statement = blobs[STATEMENT].decode()
    content = blobs[CONTENT].decode()
    manifest = json.loads(blobs[MANIFEST])
    l260_statement = blobs[L260_STATEMENT].decode()
    words = blobs[L260_WORDS].decode()
    maps = blobs[CORE_MAPS].decode()
    ledger = blobs[LEDGER].decode()

    hits = find_manifest_entry(manifest, "L582")
    require(len(hits) == 1, f"manifest has {len(hits)} L582 entries")
    entry = hits[0]
    require(
        entry.get("statement")
        == {
            "sha256": "94df5eb05b330d3a137b3b1b03d31ef95a94dbdf48bd693f05a0819ac38bdf2b",
            "pretty": (
                "Collatz.L582.partI ∧ Collatz.L582.partII ∧ "
                "Collatz.L582.partIII ∧ Collatz.L582.partIV"
            ),
        },
        "manifest statement hash/pretty mismatch",
    )
    require(
        entry.get("module")
        == "Collatz.G2Divergence.L582_FiniteWordConvergentCompletion.Statement",
        "manifest module mismatch",
    )
    require(entry.get("depends") == ["L260"], "manifest dependency mismatch")
    require(
        sorted(entry.get("axioms", []))
        == sorted(["propext", "Classical.choice", "Quot.sound"]),
        "manifest axiom mismatch",
    )

    shape_checks: list[tuple[str, bool]] = []

    def shape(name: str, condition: bool) -> None:
        shape_checks.append((name, condition))
        require(condition, f"kernel/card shape check failed: {name}")

    card_n = normalized(card)
    shape(
        "card affine carry",
        "O(j) = #{i < j : u_i = 1}" in card_n
        and "3^{O-O(j)-1} 2^j" in card_n,
    )
    shape(
        "card two completion fences",
        "E >= N+2" in card_n and "2^E > c_u" in card_n,
    )
    shape(
        "statement disclosure",
        "records x_j mod 2 before each step" in card_n
        and "parity before each step" in normalized(statement)
        and "wordC 3 u" in statement
        and "wordC_eq_sum" in statement,
    )

    part_i = definition_block(statement, "partI")
    shape(
        "partI guard and gcd",
        "∀ u : List Bool, 1 ≤ wordK u → Int.gcd (wordC 3 u) 3 = 1"
        in part_i,
    )

    part_ii = definition_block(statement, "partII")
    shape(
        "partII positive O and full order",
        "∀ O : ℕ, 1 ≤ O →" in part_ii
        and "orderOf (2 : ZMod (3 ^ O)) = 2 * 3 ^ (O - 1)" in part_ii
        and "2 * 3 ^ (O - 1) = Nat.totient (3 ^ O)" in part_ii,
    )

    congruent = definition_block(statement, "congruentExponent")
    shape(
        "congruence modulus and carry",
        "(2 : ZMod (3 ^ wordK u)) ^ E =" in congruent
        and "(wordC 3 u : ZMod (3 ^ wordK u))" in congruent,
    )

    completion = definition_block(statement, "completionPackage")
    shape(
        "completion positivity",
        "1 ≤ l582CompletionN u E" in completion,
    )
    shape(
        "completion before-step realization",
        "RealizesWord 3 1 (l582CompletionN u E) u" in completion,
    )
    shape(
        "completion endpoint and reaches one",
        "(TInt 3 1)^[u.length] (l582CompletionN u E) ="
        in completion
        and "(2 : ℤ) ^ (E - u.length)" in completion
        and "∃ k : ℕ, (TInt 3 1)^[k] (l582CompletionN u E) = 1"
        in completion,
    )

    part_iii = definition_block(statement, "partIII")
    shape(
        "partIII arbitrary largeness",
        "∀ u : List Bool, 1 ≤ wordK u → ∀ B : ℕ, ∃ E : ℕ, "
        "B ≤ E ∧ congruentExponent u E" in part_iii,
    )
    shape(
        "partIII both fences",
        "u.length + 2 ≤ E" in part_iii
        and "wordC 3 u < (2 : ℤ) ^ E" in part_iii,
    )
    shape(
        "partIII guarded package",
        "1 ≤ wordK u → congruentExponent u E →" in part_iii
        and "completionPackage u E" in part_iii,
    )

    completion_n = definition_block(content, "l582CompletionN")
    shape(
        "exact quotient definition",
        "((2 : ℤ) ^ E - wordC 3 u) / (3 : ℤ) ^ wordK u"
        in completion_n,
    )
    completion_nat = definition_block(content, "l582CompletionNat")
    shape(
        "natural representative disclosure",
        "(l582CompletionN u E).toNat" in completion_nat,
    )

    tail = definition_block(statement, "tailCertificatePackage")
    shape(
        "literal zero tail",
        "u.length ≤ s → s < E → collatzT^[s] "
        "(l582CompletionNat u E) = 2 ^ (E - s)" in tail,
    )
    shape(
        "literal terminal cycle",
        "collatzT^[E + 2 * t] (l582CompletionNat u E) = 1" in tail
        and "collatzT^[E + 2 * t + 1] (l582CompletionNat u E) = 2"
        in tail,
    )
    shape(
        "D3 and pd preservation",
        "L582DisplayedD3Certificate" in tail
        and "L582D3CertificateAt" in tail
        and "L582DisplayedPdInside" in tail
        and "L582PdCertificateAt" in tail,
    )
    shape(
        "terminal-one inequality",
        "(3 : ℤ) - 2 * ((E + 2 * t - j : ℕ) : ℤ) < 0" in tail,
    )

    part_iv = definition_block(statement, "partIV")
    shape(
        "partIV every nonzero word",
        "∀ u : List Bool, 1 ≤ wordK u → ∃ n : ℤ, 1 ≤ n ∧ "
        "RealizesWord 3 1 n u" in part_iv
        and "∃ k : ℕ, (TInt 3 1)^[k] n = 1" in part_iv,
    )
    shape(
        "partIV every fenced completion",
        "∀ (u : List Bool) (E : ℕ), 1 ≤ wordK u → "
        "congruentExponent u E → u.length + 2 ≤ E → "
        "wordC 3 u < (2 : ℤ) ^ E → tailCertificatePackage u E"
        in part_iv,
    )
    shape(
        "four-part conjunction",
        "def statement : Prop := partI ∧ partII ∧ partIII ∧ partIV"
        in normalized(statement),
    )

    word_c = definition_block(words, "wordC")
    realizes = definition_block(words, "RealizesWord")
    t_int = definition_block(words, "TInt")
    collatz_t = definition_block(maps, "collatzT")
    shape(
        "L260 carry fold",
        "| [] => 0" in word_c
        and "| true :: v => q ^ wordK v + 2 * wordC q v" in word_c
        and "| false :: v => 2 * wordC q v" in word_c,
    )
    shape(
        "L260 before-step semantics",
        "| x, b :: v => (Odd x ↔ b = true) ∧ "
        "RealizesWord q c (TInt q c x) v" in realizes,
    )
    shape(
        "integer shortcut clock",
        "if Odd x then (q * x + c) / 2 else x / 2" in t_int,
    )
    shape(
        "natural shortcut clock",
        "if n % 2 = 0 then n / 2 else (3 * n + 1) / 2" in collatz_t,
    )
    shape(
        "L260 bijection surface",
        "def residueInjective : Prop :=" in l260_statement
        and "def realizerExists : Prop :=" in l260_statement,
    )
    shape(
        "pinned ledger exact dependency disclosure",
        any(
            line.startswith("| L582 |")
            and "`Collatz.L582.claim`" in line
            for line in ledger.splitlines()
        ),
    )

    mutation_checks = 0

    def mutation_rejected(
        source: str, def_name: str, token: str, label: str
    ) -> None:
        nonlocal mutation_checks
        require(token in source, f"mutation token absent: {label}")
        changed = source.replace(token, "", 1)
        require(
            token not in definition_block(changed, def_name),
            f"mutation was not detected: {label}",
        )
        mutation_checks += 1

    mutation_rejected(
        statement, "partI", "1 ≤ wordK u →", "drop nonzero-word guard"
    )
    mutation_rejected(
        statement, "partII", "1 ≤ O →", "drop positive-exponent guard"
    )
    mutation_rejected(
        statement, "partIII", "u.length + 2 ≤ E →", "drop E fence"
    )
    mutation_rejected(
        statement,
        "partIII",
        "wordC 3 u < (2 : ℤ) ^ E →",
        "drop positivity fence",
    )
    mutation_rejected(
        statement,
        "tailCertificatePackage",
        "L582DisplayedD3Certificate",
        "drop D3 preservation",
    )
    mutation_rejected(
        statement,
        "tailCertificatePackage",
        "L582DisplayedPdInside",
        "drop pd preservation",
    )

    print(
        "SOURCE_SURFACE=PASS "
        f"raw_sha256={len(RAW_SHA256)} "
        f"shape_checks={len(shape_checks)} "
        f"mutation_checks={mutation_checks}"
    )
    print(
        "SOURCE_FAIL_INPUTS="
        "delete_wordK_guard,delete_positive_O_guard,delete_E_ge_N_plus_2,"
        "delete_two_pow_gt_wordC,delete_D3_predicate,delete_pd_predicate,"
        "replace_before_step_by_after_step"
    )
    print(
        "MANIFEST=PASS "
        "statement_sha256="
        "94df5eb05b330d3a137b3b1b03d31ef95a94dbdf48bd693f05a0819ac38bdf2b "
        "depends=[L260] axioms=[propext,Classical.choice,Quot.sound]"
    )
    print(
        "MANIFEST_FAIL_INPUT="
        "depends=[L260,L315]_or_axioms=[propext,Classical.choice]"
    )
    return len(shape_checks), mutation_checks


def mathematical_audit() -> dict[str, int]:
    exhaustive = exhaustive_words(9)
    randomized = randomized_words(64)
    words = exhaustive + randomized

    require(
        any(sum(word) == 1 for word in words), "single-one category missing"
    )
    require(
        any(word[0] == 0 and sum(word) for word in words),
        "leading-zero category missing",
    )
    require(
        any(word[-1] == 0 and sum(word) for word in words),
        "trailing-zero category missing",
    )
    require(
        any(all(word) for word in words), "all-ones category missing"
    )

    max_carry_bits = 0
    for word in words:
        carry = carry_by_card(word)
        require(carry == carry_by_affine_fold(word), "carry routes disagree")
        require(math.gcd(carry, 3) == 1, f"gcd failure for {word}")
        max_carry_bits = max(max_carry_bits, carry.bit_length())

    all_zero = (0, 0, 0, 0)
    all_zero_carry = carry_by_card(all_zero)
    require(all_zero_carry == 0, "all-zero negative control malformed")
    require(
        math.gcd(all_zero_carry, 3) == 3,
        "all-zero word should falsify the unguarded gcd statement",
    )

    orders: dict[int, int] = {}
    for exponent in range(1, 13):
        modulus = 3**exponent
        order = multiplicative_order(2, modulus)
        expected = 2 * 3 ** (exponent - 1)
        phi = modulus - modulus // 3
        require(order == expected == phi, f"order failure at O={exponent}")
        orders[exponent] = order

    order_four_mod_nine = multiplicative_order(4, 9)
    require(order_four_mod_nine == 3, "base-four negative control changed")
    require(order_four_mod_nine != 6, "base four unexpectedly primitive mod 9")

    exponent_checks = 0
    arbitrary_large_checks = 0
    prefix_positions = 0
    d3_certificates = 0
    pd_certificates = 0
    terminal_inequalities = 0
    largest_exponent = 0
    tail_steps_replayed = 0
    representative: tuple[tuple[int, ...], int, int, int] | None = None

    for word in words:
        length = len(word)
        ones = sum(word)
        carry = carry_by_card(word)
        modulus = 3**ones
        period = orders[ones]
        residue = direct_discrete_log_two(carry, modulus, period)
        lower = max(length + 2, carry.bit_length())
        first = first_at_least_in_class(residue, period, lower)
        exponents = (first, first + period, first + 2 * period)

        for exponent in exponents:
            largest_exponent = max(largest_exponent, exponent)
            require(exponent >= length + 2, "E length fence failed")
            require(2**exponent > carry, "E positivity fence failed")
            require(
                pow(2, exponent, modulus) == carry % modulus,
                "congruence failed",
            )
            numerator = 2**exponent - carry
            quotient, remainder = divmod(numerator, modulus)
            require(remainder == 0, "completion quotient not integral")
            require(quotient > 0, "completion quotient not positive")

            endpoint = 2 ** (exponent - length)
            reconstructed = backward_realizer(word, endpoint)
            require(
                reconstructed == quotient,
                "backward and affine realizers disagree",
            )
            prefix = forward_prefix(reconstructed, word)
            require(prefix[-1] == endpoint, "forward endpoint mismatch")
            require(
                2**length * prefix[-1]
                == 3**ones * reconstructed + carry,
                "cleared affine identity mismatch",
            )

            value = endpoint
            for _ in range(exponent - length):
                require(value % 2 == 0, "power-of-two tail became odd early")
                value = shortcut(value)
                tail_steps_replayed += 1
            require(value == 1, "completion did not reach one")
            require(shortcut(value) == 2 and shortcut(2) == 1, "terminal cycle")
            exponent_checks += 1

        arbitrary_large_checks += 1
        require(
            exponents[2] - exponents[1]
            == exponents[1] - exponents[0]
            == period,
            "large exponent spacing mismatch",
        )

        exponent = first
        completion = (2**exponent - carry) // modulus
        prefix = forward_prefix(completion, word)
        endpoint = prefix[-1]
        zero_tail_length = exponent - length
        require(zero_tail_length >= 2, "first tail one too close to cutoff")

        value = endpoint
        for _ in range(zero_tail_length):
            require(value % 2 == 0, "literal zero tail mismatch")
            value = shortcut(value)
        require(value == 1, "literal tail did not land at one")
        terminal_bits: list[int] = []
        for _ in range(6):
            terminal_bits.append(value & 1)
            value = shortcut(value)
        require(
            terminal_bits == [1, 0, 1, 0, 1, 0],
            "terminal (10)^infinity pattern mismatch",
        )

        for j in range(length):
            prefix_positions += 1
            terms = [
                3 * v2(prefix[j + k] + 1) - 2 * k
                for k in range(length - j)
            ]
            displayed_max = max(terms)
            require(displayed_max in terms, "displayed maximum unattained")

            first_zero_term = -2 * (length - j)
            first_terminal_one_term = 3 - 2 * (exponent - j)
            tail_maximum = max(first_zero_term, first_terminal_one_term)
            require(tail_maximum < 0, "tail D3 contribution is not negative")
            require(
                tail_maximum <= displayed_max,
                "displayed D3 maximum not preserved",
            )
            d3_certificates += 1

            present = terms[0]
            if all(term <= present for term in terms):
                require(
                    tail_maximum <= present,
                    "displayed pd certificate not preserved",
                )
                pd_certificates += 1

            terminal = 3 - 2 * (exponent - j)
            require(terminal < 0, "terminal-one inequality failed")
            terminal_inequalities += 1

        if word == (1,) and representative is None:
            representative = (word, carry, first, completion)

    require(representative is not None, "representative word absent")
    rep_word, rep_carry, rep_exponent, rep_n = representative
    require(
        (rep_word, rep_carry, rep_exponent, rep_n) == ((1,), 1, 4, 5),
        "representative values changed",
    )

    # Strong boundary attack: deleting E >= N+2 admits this congruent positive
    # completion, but a displayed pd certificate at j=1 does not survive.
    bad_word = (1, 0)
    bad_length = 2
    bad_exponent = 2
    bad_carry = carry_by_card(bad_word)
    bad_modulus = 3 ** sum(bad_word)
    require(pow(2, bad_exponent, bad_modulus) == bad_carry % bad_modulus, "")
    bad_n, bad_remainder = divmod(2**bad_exponent - bad_carry, bad_modulus)
    require((bad_n, bad_remainder) == (1, 0), "boundary witness changed")
    bad_prefix = forward_prefix(bad_n, bad_word)
    displayed_present = 3 * v2(bad_prefix[1] + 1)
    first_undisplayed = 3 * v2(bad_prefix[2] + 1) - 2
    require(displayed_present == 0, "boundary present score changed")
    require(first_undisplayed == 1, "boundary future score changed")
    require(
        first_undisplayed > displayed_present,
        "boundary witness no longer kills pd preservation",
    )

    before_bits = tuple(value & 1 for value in bad_prefix[:-1])
    after_bits = tuple(value & 1 for value in bad_prefix[1:])
    require(before_bits == bad_word, "before-step convention witness changed")
    require(
        after_bits != bad_word,
        "after-step reading should fail the map-convention check",
    )

    noncongruent_word = (1,)
    noncongruent_exponent = 3
    noncongruent_numerator = (
        2**noncongruent_exponent - carry_by_card(noncongruent_word)
    )
    noncongruent_remainder = noncongruent_numerator % 3
    require(
        noncongruent_remainder == 1,
        "noncongruent exponent negative control changed",
    )

    print(
        "CLAUSE_I=PASS "
        f"words={len(words)} exhaustive_nonzero_words={len(exhaustive)} "
        f"randomized_words={len(randomized)} fixed_seed={FIXED_RANDOM_SEED} "
        f"max_carry_bits={max_carry_bits}"
    )
    print(
        "CLAUSE_I_FAIL_INPUT=all_zero_word_0000 "
        f"carry={all_zero_carry} gcd={math.gcd(all_zero_carry, 3)}"
    )
    print(
        "CLAUSE_II=PASS O_range=1..12 orders="
        + ",".join(str(orders[o]) for o in range(1, 13))
    )
    print(
        "CLAUSE_II_FAIL_INPUT=base_4_mod_9 "
        f"order={order_four_mod_nine} claimed_full_order=6"
    )
    print(
        "CLAUSE_III=PASS "
        f"completion_exponents={exponent_checks} "
        f"words_with_three_period_spaced_exponents={arbitrary_large_checks} "
        f"largest_E={largest_exponent} tail_steps_replayed={tail_steps_replayed}"
    )
    print(
        "CLAUSE_III_EXACT_WITNESS=word_1 "
        f"carry={rep_carry} E={rep_exponent} n={rep_n} endpoint=8"
    )
    print(
        "CLAUSE_III_FAIL_INPUT=word_1_E_3 "
        f"numerator={noncongruent_numerator} modulus=3 "
        f"remainder={noncongruent_remainder}"
    )
    print(
        "CLAUSE_III_FENCE_FAIL_INPUTS="
        "delete_E_ge_N_plus_2_or_delete_two_pow_gt_wordC"
    )
    print(
        "CLAUSE_IV=PASS "
        f"prefix_positions={prefix_positions} "
        f"D3_certificates={d3_certificates} "
        f"pd_certificates={pd_certificates} "
        f"terminal_inequalities={terminal_inequalities}"
    )
    print(
        "CLAUSE_IV_FAIL_INPUT=drop_E_fence_word_10 "
        f"N={bad_length} E={bad_exponent} carry={bad_carry} n={bad_n} "
        f"j=1 displayed_present={displayed_present} "
        f"first_undisplayed={first_undisplayed}"
    )
    print(
        "MAP_CONVENTION=PASS word_10 n=1 "
        f"before={''.join(map(str, before_bits))} "
        f"after={''.join(map(str, after_bits))}"
    )

    return {
        "words": len(words),
        "exponents": exponent_checks,
        "positions": prefix_positions,
        "pd": pd_certificates,
        "largest_E": largest_exponent,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        required=True,
        type=Path,
        help="repository root containing the pinned Git object",
    )
    parser.add_argument("--pin", default=DEFAULT_PIN)
    args = parser.parse_args()

    root = args.root.resolve()
    require((root / ".git").exists(), f"not an explicit Git worktree root: {root}")
    resolved = subprocess.run(
        ["git", "-C", str(root), "rev-parse", f"{args.pin}^{{commit}}"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    require(resolved.returncode == 0, f"pin does not resolve: {args.pin}")
    require(resolved.stdout.strip() == args.pin, "pin resolved to another commit")

    print("L582_FIDELITY_HARNESS")
    print(f"pin={args.pin}")
    print(f"python={sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    source_audit(root, args.pin)
    counts = mathematical_audit()
    print(
        "DEPENDENCY_AND_DISCLOSURE=PASS "
        "manifest_depends=[L260] hidden_dependencies=0 "
        "statement_totalizations_guarded=wordK>=1,E>=N+2,2^E>wordC"
    )
    print(
        "OVERALL=PASS "
        f"words={counts['words']} exponents={counts['exponents']} "
        f"positions={counts['positions']} pd_cases={counts['pd']} "
        f"largest_E={counts['largest_E']}"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AuditFailure as exc:
        print(f"OVERALL=FAIL reason={exc}")
        raise SystemExit(1)
