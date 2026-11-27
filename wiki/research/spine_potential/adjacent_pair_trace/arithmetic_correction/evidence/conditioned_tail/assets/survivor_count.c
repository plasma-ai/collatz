#include <stdint.h>
#include <stdio.h>

/* Exact finite first-descent census. The overflow guard is part of the check. */
int main(void) {
    const uint64_t lo = 1ULL << 27;
    const uint64_t hi = 1ULL << 28;
    uint64_t s231 = 0;
    uint64_t s259 = 0;
    for (uint64_t m = lo + 1; m <= hi; ++m) {
        __uint128_t x = m;
        for (unsigned t = 1; t <= 259; ++t) {
            if (x & 1) {
                if (x > (~(__uint128_t)0 - 1) / 3) {
                    fputs("integer overflow would occur\n", stderr);
                    return 2;
                }
                x = (3 * x + 1) / 2;
            } else {
                x /= 2;
            }
            if (x < m) {
                break;
            }
            if (t == 231) {
                ++s231;
            }
            if (t == 259) {
                ++s259;
            }
        }
    }
    printf("%llu %llu %llu\n", (unsigned long long)lo,
           (unsigned long long)s231, (unsigned long long)s259);
    return 0;
}
