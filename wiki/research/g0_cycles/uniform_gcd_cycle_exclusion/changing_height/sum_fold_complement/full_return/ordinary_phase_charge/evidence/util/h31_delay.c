/* Exact negative normal loop used in the H31 delayed-return control. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

int main(void) {
    const uint64_t d = UINT64_C(2147483647), length = UINT64_C(23091222);
    const uint64_t base_length = UINT64_C(11545611);
    __int128 w = 1;
    uint64_t base_total = 0, base_peak = 0;
    unsigned base_last = 0, base_max_before_last = 0;
    for (uint64_t i = 0; i < base_length; ++i) {
        /* All retained states fit uint64; refuse before signed overflow. */
        if (w < -(__int128)UINT64_MAX || w > (__int128)UINT64_MAX) return 6;
        __int128 raw = 3*w-d;
        __uint128_t mag = raw < 0 ? -raw : raw;
        unsigned a = 0;
        if (mag == 0) return 7;
        while ((mag & 1) == 0) { mag >>= 1; ++a; }
        w = raw < 0 ? -(__int128)mag : (__int128)mag;
        if (w >= 0 || mag > UINT64_MAX) return 8;
        if (mag > base_peak) base_peak = (uint64_t)mag;
        base_total += a;
        base_last = a;
        if (i+1 < base_length && a > base_max_before_last) base_max_before_last = a;
    }
    if (w != -1 || base_total != UINT64_C(23091106) || base_last != 32
        || base_max_before_last != 24 || base_peak != UINT64_C(4948022932601471)) return 9;
    __uint128_t y = 1, peak = 1;
    uint64_t total = 0, high = 0;
    unsigned maxa = 0;
    for (uint64_t i = 0; i < length; ++i) {
        if (y > (~(__uint128_t)0 - d) / 3) return 2;
        __uint128_t raw = 3*y+d;
        unsigned a = 0;
        while ((raw & 1) == 0) { raw >>= 1; ++a; }
        y = raw;
        if (y > peak) peak = y;
        total += a;
        high += a > 31;
        if (a > maxa) maxa = a;
        if (y == 1 && i+1 != length) return 3;
    }
    if (y != 1 || total != UINT64_C(46185374) || high != 1 || maxa != 32) return 4;
    if (peak > UINT64_MAX) return 5;
    printf("{\"length\":%" PRIu64 ",\"total\":%" PRIu64 ",\"high\":%" PRIu64 ",\"max_alpha\":%u,\"peak\":%" PRIu64
           ",\"base_length\":%" PRIu64 ",\"base_total\":%" PRIu64 ",\"base_peak\":%" PRIu64 "}\n",
           length, total, high, maxa, (uint64_t)peak, base_length, base_total, base_peak);
    return 0;
}
