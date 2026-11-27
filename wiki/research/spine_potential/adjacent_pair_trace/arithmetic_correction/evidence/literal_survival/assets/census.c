#include <stdint.h>
#include <stdio.h>
/* Survivors of (2^27,2^28] at t=231: print m, x_231 (decimal), and whether alive at 259. */
static void pr128(__uint128_t v, char *buf) {
    char tmp[64]; int n = 0;
    if (v == 0) { buf[0]='0'; buf[1]=0; return; }
    while (v) { tmp[n++] = '0' + (int)(v % 10); v /= 10; }
    for (int i = 0; i < n; i++) buf[i] = tmp[n-1-i];
    buf[n] = 0;
}
int main(void) {
    const uint64_t lo = 1ULL << 27, hi = 1ULL << 28;
    uint64_t s231 = 0, s259 = 0;
    char b1[64];
    for (uint64_t m = lo + 1; m <= hi; ++m) {
        __uint128_t x = m, x231 = 0;
        int alive259 = 0;
        unsigned t;
        for (t = 1; t <= 259; ++t) {
            if (x & 1) {
                if (x > (~(__uint128_t)0 - 1) / 3) { fputs("overflow\n", stderr); return 2; }
                x = (3 * x + 1) / 2;
            } else x /= 2;
            if (x < m) break;
            if (t == 231) { ++s231; x231 = x; }
            if (t == 259) { ++s259; alive259 = 1; }
        }
        if (t > 231) { pr128(x231, b1); printf("S %llu %s %d\n", (unsigned long long)m, b1, alive259); }
    }
    printf("T %llu %llu\n", (unsigned long long)s231, (unsigned long long)s259);
    return 0;
}
