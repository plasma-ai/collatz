/* Exhaustive minimum-numerator scan for positive offset q at prescribed
   shortcut period n and odd-step count k up to cap. Iterates over all odd
   a <= cap coprime to 3 using the exact step pattern +4, +2 from a = 1.
   Any 64-bit overflow guard hit is emitted as "wide" for arbitrary-precision
   replay in evidence/main.py. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    if (argc != 5) return 2;
    uint64_t q = strtoull(argv[1], NULL, 10);
    unsigned n = (unsigned)strtoul(argv[2], NULL, 10);
    unsigned k = (unsigned)strtoul(argv[3], NULL, 10);
    uint64_t cap = strtoull(argv[4], NULL, 10);
    if (!q || q % 2 == 0 || q % 3 == 0 || !k || k >= n || n > 10000 ||
        cap >= UINT64_MAX - 6) {
        return 2;
    }
    const uint64_t v_guard = (UINT64_MAX - q) / 3;
    uint64_t step = 4;
    for (uint64_t a = 1; a <= cap; a += step, step = 6 - step) {
        uint64_t v = a;
        unsigned t = 0;
        unsigned h = 0;
        do {
            if (v > v_guard) {
                printf("wide %" PRIu64 "\n", a);
                break;
            }
            uint64_t z = 3 * v + q;
            unsigned e = (unsigned)__builtin_ctzll(z);
            v = z >> e;
            t += e;
            ++h;
            if (v == a && t == n && h == k) printf("hit %" PRIu64 "\n", a);
        } while (v > a && t < n && h < k);
    }
    return 0;
}
