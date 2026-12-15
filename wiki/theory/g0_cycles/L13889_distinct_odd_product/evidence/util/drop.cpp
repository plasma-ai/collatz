// Check for a 19/20 drop within 1030 shortcuts on [2^24, 2^39).
// The calling program compiles this verifier and checks the final counts.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <cstdint>
#include <iostream>

using namespace std;
using Wide = unsigned __int128;

struct Row {
    uint64_t power, endpoint, residue;
};

constexpr uint64_t low = 1ULL << 24, bits = 30;
constexpr int block = 10;
constexpr uint64_t mask = (1ULL << block)-1;
array<Row,1 << block> table;
uint64_t checked = 0, groups = 0;
int longest = 0;

// The row describes T^k(2^k q + residue) = power*q + endpoint.
void extend(Row r, int k) {
    if (k == bits) {
        ++groups;
        for (uint64_t q = (r.residue < low); q < (1ULL << (39-bits)); ++q) {
            const uint64_t x = (q << bits)+r.residue;
            Wide y = q*r.power+r.endpoint;
            int n = bits;
            while (y > 19*x/20) {
                if (n >= 1030 || y >= (Wide(1) << 118)) {
                    cerr << "Drop or size check failed at " << x << ", step " << n << endl;
                    exit(EXIT_FAILURE);
                }
                const auto &row = table[uint64_t(y)&mask];
                y = (y >> block)*row.power+row.endpoint;
                n += block;
            }
            longest = max(longest,n);
            ++checked;
        }
        return;
    }
    for (uint64_t bit : {0,1}) {
        uint64_t start = r.residue+(bit << k);
        uint64_t y = r.endpoint+r.power*bit;
        uint64_t p = y%2 ? 3*r.power : r.power;
        y = y%2 ? (3*y+1)/2 : y/2;
        if (20*p <= (19ULL << (k+1)) && 20*y <= 19*start)
            continue;
        extend({p,y,start},k+1);
    }
}

int main() {
    for (uint64_t x = 0; x <= mask; ++x) {
        uint64_t y = x, p = 1;
        for (int k = 0; k < block; ++k) {
            if (y%2) {
                y = (3*y+1)/2;
                p *= 3;
            } else y /= 2;
        }
        table[x] = {p,y,x};
    }
    extend({1,0,0},0);
    cout << groups << " groups, "
         << checked << " checks, longest " << longest << endl;
}
