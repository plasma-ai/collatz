---
name: library/stewart_1975_greatest_prime_factor
desc: |
  Stewart: large prime factors of cyclotomic values at prime and twice-prime indices.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# library/stewart_1975_greatest_prime_factor

[[library/_index|..]]

[[library/stewart_1975_greatest_prime_factor/stewart_1975_greatest_prime_factor.pdf|stewart_1975_greatest_prime_factor.pdf]]: ...

[[library/stewart_1975_greatest_prime_factor/theorem_2|theorem_2]]: Theorem 2: effective large-prime-factor bounds at prime and twice-prime
cyclotomic indices for fixed coprime positive bases.

***

## Source and version

C. L. Stewart, *The greatest prime factor of aⁿ − bⁿ*, Acta Arithmetica 26(4) (1975), 427–433.

[Public bibliographic record](https://doi.org/10.4064/aa-26-4-427-433). Journal scan in facing-page spreads; journal year verified on the printed title page. Held as [stewart_1975_greatest_prime_factor.pdf](stewart_1975_greatest_prime_factor.pdf): 266,683 bytes, SHA-256 `5414804cc4594aa0dec7426c90a1f04cd432fe663b4239ee685c36ad7ef86814`. IMPAN's article page offers the PDF "Free download under CC-BY license", no version named (https://doi.org/10.4064/aa-26-4-427-433, read 2026-10-02). The inspected PDF is retained unchanged. Page references use printed journal pagination.

## Digest and reading status

Read status: **claims checked** for Theorem 2 on p. 428 with the definitions on p. 427, inspected visually. The introduction and Theorem 1 were read for orientation; the latter is not separately extracted. No proof is verified and no numerical value for the effective threshold has been computed.

Stewart studies the largest prime divisor of a difference of powers through its homogeneous cyclotomic factors. The bases are fixed relatively prime positive integers, with the first larger than the second. The notation for the largest prime factor of a cyclotomic value is different from that for the largest prime factor of the entire difference. The factorization of the difference explains why a bound for the former also gives information about the latter, but preserving that intermediate object is important for accurate reuse.

[[library/stewart_1975_greatest_prime_factor/theorem_2|Theorem 2]] gives quantitative bounds at prime and twice-prime indices once the prime exceeds an effectively computable threshold depending on the bases. The introduction places this beside a broader theorem about indices with few distinct prime divisors. It also discusses a density-one family of indices, while distinguishing such density information from a particular prescribed index sequence. The quantitative prime-index conclusion is the only imported result here.

This source is relevant to prospective divisibility obstructions when an integer expression is forced to have prime divisors only in a restricted set. To apply it, one would need an actual cyclotomic value with fixed bases and an index meeting the theorem's condition. Large prime factors do not by themselves contradict a Collatz orbit, whose terms may have arbitrary prime factors. Moreover, a denominator such as a power of 2 minus a power of 3 generally has two independent exponents; rewriting it as a common-exponent difference is an additional hypothesis, not an automatic specialization. Affine parity-word numerators require still another bridge. The source supplies a precise prime-factor tool whose arithmetic interface must be established separately.
