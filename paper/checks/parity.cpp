// Standalone integer certificate. Compile with -O3 -std=c++17 and __int128 support.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;

void require(bool ok) {
    if (!ok) {
        fputs("Parity coefficient enclosure failed.\n", stderr);
        exit(EXIT_FAILURE);
    }
}
// Signed coordinates at scale P, upper bounds at scale Q.
// Modular powers of three use the unsigned types U and V.
using I = int64_t;
using U = uint64_t;
using L = __int128;
using V = unsigned __int128;
constexpr I P = I(1) << 48, Q = I(1) << 31;
struct Z {
    I x = 0, y = 0;
};
Z mul(Z a, Z b) {
    return {I((L(a.x) * b.x - L(a.y) * b.y) / P),
            I((L(a.x) * b.y + L(a.y) * b.x) / P)};
}
Z plusz(Z a, Z b) { return {a.x + b.x, a.y + b.y}; }
Z half(Z a) { return {a.x / 2, a.y / 2}; }
// exp(2 pi i a/P).
Z phase(U a) {
    a %= P;
    I t = L(a % (P / 4)) * 1768559438007110LL / P;
    Z z{P, 0}, r = z;
    for (int j = 1; j <= 24; j++) {
        z = {I(-L(t) * z.y / (P * j)), I(L(t) * z.x / (P * j))};
        r = plusz(r, z);
    }
    for (U j = 0; j < a / (P / 4); j++)
        r = {-r.y, r.x};
    return r;
}
// Upper bound on norm, allowing 2^-31 for arithmetic error before rounding.
I upper(Z z) {
    L s = L(z.x) * z.x + L(z.y) * z.y;
    I a = 0, b = 2 * Q;
    require(s <= L(4) * P * P);
    while (b - a > 1) {
        I c = (a + b) / 2;
        if (L(c) * c * (P / Q) * (P / Q) >= s)
            b = c;
        else
            a = c;
    }
    return b + 1;
}
// Q_17 for one period of 3^r / 2^18, then binomial averages rounded up.
void crossing() {
    constexpr int K = 17, R = 1 << (K - 1);
    vector<Z> roots(4 * R);
    for (int i = 0; i < 4 * R; i++)
        roots[i] = phase(U(i) << (48 - K - 1));
    vector<I> q(R);
    int a = 1;
    for (int r = 0; r < R; r++) {
        Z v[K + 1]{};
        v[0] = {P, 0};
        for (int j = 1; j <= K; j++) {
            int w = (unsigned(a) << (K - j)) % (4 * R);
            Z b[K + 1]{};
            for (int h = 0; h < j; h++) {
                b[h] = plusz(b[h], half(v[h]));
                b[h + 1] = plusz(b[h + 1], half(mul(roots[w], v[h])));
                w = 3 * w % (4 * R);
            }
            copy(b, b + K + 1, v);
        }
        for (auto z : v)
            q[r] += upper(z);
        a = 3 * a % (4 * R);
    }
    for (int n = 1; n <= 5000; n++) {
        I f = q[0];
        for (int r = 0; r < R - 1; r++)
            q[r] = (q[r] + q[r + 1] + 1) / 2;
        q.back() = (q.back() + f + 1) / 2;
        if (n == 150 || n == 2000 || n == 5000) {
            I u = *max_element(q.begin(), q.end());
            printf("block %d max %lld / 2^31\n", n, (long long)u);
            require(1000 * u < Q * (n == 150 ? 80 : n == 2000 ? 40 : 20));
        }
    }
}
constexpr int D = 40, N = 1024, LIMIT = 1 << 22;
// Row i starts at m = i-D. Build 3^(-D) limb by limb in base 2^64,
// then the successive powers of three, all modulo 2^1152.
void central() {
    constexpr int W = 18, A = 2 * D + N + 1;
    array<array<U, W>, A> p{};
    p[0][0] = 1;
    for (int d = 0; d < D; d++) {
        U carry = 0;
        for (int j = 0; j < W; j++) {
            U x = (p[0][j] - carry) * U(0xaaaaaaaaaaaaaaabULL);
            V t = V(3) * x + carry;
            require(U(t) == p[0][j]);
            p[0][j] = x;
            carry = U(t >> 64);
        }
    }
    for (int i = 1; i < A; i++) {
        U carry = 0;
        for (int j = 0; j < W; j++) {
            V t = V(3) * p[i - 1][j] + carry;
            p[i][j] = U(t);
            carry = U(t >> 64);
        }
    }
    // Start with a terminal value of one. Increasing i reads the old
    // values at i and i+1 before overwriting the first of the two.
    vector<Z> v(A, {P, 0});
    for (int l = N; l >= 1; l--) {
        for (int i = 0; i < 2 * D + l; i++) {
            int t = l + 1 - 48;
            U a;
            if (t < 0)
                a = p[i][0] << (-t);
            else
                a = U(((V(p[i][t / 64 + 1]) << 64) | p[i][t / 64]) >> (t % 64));
            v[i] = half(plusz(v[i], mul(phase(a), v[i + 1])));
        }
    }
    Z s{};
    for (int i = 0; i <= 2 * D; i++)
        s = plusz(s, v[i]);
    printf("central (%lld,%lld) / 2^48\n", (long long)s.x, (long long)s.y);
    require(1000 * L(s.x) < -19 * P && 1000 * L(s.y) < -282 * P);
}
// Upper bounds for six-bit blocks, indexed by a phase grid and count.
// The second term in the minimum includes the error across the grid cell.
void middle() {
    constexpr int B = 6, MB = 20, K = 15, R = 1 << K;
    vector<array<I, B + 1>> table(R);
    vector<Z> roots(R);
    for (int i = 0; i < R; i++)
        roots[i] = phase(U(i) << (48 - K));
    for (int a = 0; a < R; a++) {
        Z z[B + 1]{};
        I cnt[B + 1]{}, sum[B + 1]{};
        for (int w = 0; w < (1 << B); w++) {
            int m = 0, h = 0;
            for (int j = 0; j < B; j++)
                if ((w >> j) & 1) {
                    m = 3 * m + (1 << j);
                    h++;
                }
            z[h] = plusz(z[h], roots[(a * m) % R]);
            cnt[h]++;
            sum[h] += m;
        }
        for (int h = 0; h <= B; h++) {
            Z b{z[h].x / (1 << B), z[h].y / (1 << B)};
            table[a][h] =
                min(cnt[h] * (Q >> B), upper(b) + 7 * sum[h] * (Q >> (B + K)));
        }
    }
    // 3^(-LIMIT) modulo 2^128 by Newton inversion and squaring.
    V inv3 = 1;
    for (int j = 0; j < 8; j++)
        inv3 *= 2 - 3 * inv3;
    require(3 * inv3 == 1);
    for (int i = 0; i < 22; i++)
        inv3 *= inv3;
    // At stage j, v[i] bounds the remaining factor at l=1+6j, m=i-LIMIT.
    // Upper bounds sum to at most Q per table row, so the dot products
    // and the rounding adjustment are strictly below 2^63.
    vector<I> v(2 * LIMIT + B * MB, Q);
    for (int j = MB - 1; j >= 0; j--) {
        int t = 1 + (j + 1) * B - K;
        V p = inv3;
        for (int i = 0; i < 2 * LIMIT + j * B; i++, p *= 3) {
            unsigned r = unsigned(t < 0 ? p << (-t) : p >> t) % R;
            I s = 0;
            for (int h = 0; h <= B; h++)
                s += v[i + h] * table[r][h];
            v[i] = (s + Q - 1) / Q;
        }
    }
    I u = 0;
    for (int i = 1; i < 2 * LIMIT; i++)
        if (i < LIMIT - D || i > LIMIT + D)
            u += v[i];
    printf("middle %lld / 2^31\n", (long long)u);
    require(250 * u < Q);
}
int main() {
    central();
    crossing();
    middle();
}
