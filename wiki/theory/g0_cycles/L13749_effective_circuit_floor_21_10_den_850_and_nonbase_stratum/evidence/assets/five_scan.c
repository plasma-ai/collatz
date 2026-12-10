/* Exhaustive scan of all odd positive numerators a <= 5 * 2^24 with gcd(a, 15) = 1
   under the offset-5 shortcut map v -> (3v + 5) / 2^e. Any seed hitting the
   64-bit overflow guard or step cap is emitted as "replay" for arbitrary-precision
   verification in evidence/main.py. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

int main(void) {
    const uint64_t cap = UINT64_C(5) << 24;
    uint64_t checked = 0;
    for (uint64_t a = 1; a <= cap; a += 2) {
        if (a % 3 == 0 || a % 5 == 0) continue;
        ++checked;
        uint64_t v = a;
        unsigned t = 0;
        for (;;) {
            if (v > (UINT64_MAX - 5) / 3 || t >= 1000) {
                printf("replay %" PRIu64 "\n", a);
                break;
            }
            uint64_t z = 3 * v + 5;
            unsigned e = (unsigned)__builtin_ctzll(z);
            v = z >> e;
            t += e;
            if (v <= a) {
                if (v == a) printf("return %" PRIu64 "\n", a);
                break;
            }
        }
    }
    printf("tested %" PRIu64 "\n", checked);
    return 0;
}
