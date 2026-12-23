// A correction interval in S + T + T for both possible input digits.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif

using namespace std;
using I = uint64_t;
constexpr int MARKS = 7;
constexpr int M = 2187;
constexpr I J = I(1) << 26;
constexpr int words = (32 * J / M + 63) / 64;
using Bits = vector<I>;

void append(Bits &target, const Bits &source, int x) {
    assert(x >= 0);
    int offset = x / 64, s = x % 64;
    if (offset >= words) return;
    for (int j = 0; j < words - offset; ++j)
        target[j + offset] |= source[j] << s;
    if (s)
        for (int j = 0; j < words - offset - 1; ++j)
            target[j + offset + 1] |= source[j] >> (64 - s);
}

bool interval(const Bits &a, int want) {
    int length = 0;
    for (I v : a) {
        if (v == ~I(0)) {
            length += 64;
        } else {
            // want exceeds 64, so a successful run cannot be internal to v.
            if (length + __builtin_ctzll(~v) >= want) return true;
            length = __builtin_clzll(~v);
        }
        if (length >= want) return true;
    }
    return false;
}

constexpr I scale = I(1)<<36;
I charge(const Bits &a, int want) {
    if (interval(a, want)) return 0;
    assert(MARKS < 8);
    vector<int> z(words + 1);
    for (int j = 0; j < words; ++j)
        z[j+1] = z[j] + __builtin_popcountll(~a[j]);
    I best = 1000*scale;
    for (int f : {65,68,72,80,96,112,128,160,192,240}) {
        int n = (f * want + 4095) / 4096;
        int choices = 64 * n - want + 1;
        assert(choices > 0);
        int holes = 64 * n;
        for (int i = n; i <= words; ++i)
            holes = min(holes, z[i] - z[i-n]);
        if (holes < choices) {
            I good = choices - holes;
            best = min(best, (scale * holes + good - 1) / good);
        }
    }
    assert(best < 1000*scale);
    return best;
}

void check(int digit, int numerator, I target) {
    const I limit = numerator * J / 8;
    const int countC = 1 + (J + (limit + 2) / 3 + M - 1) / M;
    I total = 0;
    assert(countC > 64);
    vector<vector<int>> rows(3 * M);
    auto enumerate = [&](auto &&self, I n, int start, int left) -> void {
        if (!left) {
            rows[n % (3 * M)].push_back(int(n / (3 * M)));
            return;
        }
        for (int j = start; j + left <= 31; ++j) {
            I next = 3 * n + (I(1) << j);
            if (next > (I(5) << 31)) break;
            self(self, next, j + 1, left - 1);
        }
    };
    enumerate(enumerate, 0, 0, MARKS);
    Bits single(words), pairSum(words), tripleSum(words);
    int checked = 0, maxWidth = 0;
    for (int r = 1; r < 3 * M; ++r) if (r % 3 && (!digit || r % 3 == 3 - digit)) {
        auto &v = rows[r];
        sort(v.begin(), v.end());
        assert(!v.empty());
        int lo = v.front();
        fill(single.begin(), single.end(), 0);
        fill(pairSum.begin(), pairSum.end(), 0);
        fill(tripleSum.begin(), tripleSum.end(), 0);
        for (int q : v) {
            int x = q - lo;
            if (x < 64 * words) single[x / 64] |= I(1) << (x % 64);
        }
        for (int q : v) append(pairSum, single, q - lo);
        int width = -1;
        for (int q : v) {
            if (I(q) * 3 * M + r > limit) break;
            width = q - lo;
            append(tripleSum, pairSum, width);
        }
        assert(width >= 0);
        total += charge(tripleSum, countC + width);
        ++checked;
        maxWidth = max(maxWidth, width);
    }
    printf("slices %d  correction count %d  maximum width %d\n",
           checked, countC, maxWidth);
    printf("marks %d digit %d total %llu scale %llu\n", MARKS, digit,
           (unsigned long long)total, (unsigned long long)(checked * scale));
    fflush(stdout);
    assert(checked == (digit ? M : 2*M));
    assert(__uint128_t(total) * 1000000 <= __uint128_t(target)*checked*scale);
}

int main() {
    check(1, 6, 40);
    check(2, 12, 2);
}
