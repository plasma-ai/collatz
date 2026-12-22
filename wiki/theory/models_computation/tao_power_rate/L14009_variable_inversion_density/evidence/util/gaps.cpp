// Bound missing header residues within each fixed unit class modulo 3^m.
// The bitset shifts and five-mark initialization are from headers.cpp.
#include <algorithm>
#include <array>
#include <stdexcept>
#include <cstdint>
#include <iostream>
#include <vector>
using Word = std::uint64_t;
using Bits = std::vector<Word>;

static void include_rotation(Bits& a, const Bits& b, int modulus, int d) {
    const int words = (modulus + 63)/64;
    const int left = d / 64, right = (modulus - d) / 64;
    const int l = d % 64, r = (modulus - d) % 64;
    if (!l) {
        for (int i = left; i < words; ++i) a[i] |= b[i-left];
    } else {
        a[left] |= b[0] << l;
        for (int i = left+1; i < words; ++i)
            a[i] |= (b[i-left] << l) | (b[i-left-1] >> (64-l));
    }
    if (!r) {
        for (int i = right; i < words; ++i) a[i-right] |= b[i];
    } else {
        for (int i = right; i+1 < words; ++i)
            a[i-right] |= (b[i] >> r) | (b[i+1] << (64-r));
        a[words-1-right] |= b[words-1] >> r;
    }
    a.back() &= (Word(1) << (modulus % 64)) - 1;
}

using namespace std;
constexpr int width = 132;
using Powers = array<Word, width>;


// Insert all five-mark words with smallest mark at position b and residue a modulo 243.
// For fixed first four marks the residue determines the last position, if it exists.
static void seed(Bits& f, const Powers& p, int b, int a, Word P, const array<int,243>& pos) {
    for (int i=b+1; i<width-3; i++) {
        Word s = 81*p[b] + 27*p[i];
        for (int j=i+1; j<width-2; j++) {
            Word t = s + 9*p[j];
            for (int k=j+1; k<width-1; k++) {
                Word u = t + 3*p[k];
                int l = pos[(a + 243 - u%243)%243];
                if (l > k) {
                    Word v = ((u+p[l])%P)/243;
                    f[v/64] |= Word(1) << (v%64);
                }
            }
        }
    }
}

struct Test {
    int m, h;
    unsigned largest = 0;
};

struct Range {
    int marks, first, last;
};

constexpr int power3(int i) { return i ? 3*power3(i-1) : 1; }

static unsigned max_missing(const Bits& f, int modulus, int classes) {
    vector<unsigned> gaps(classes);
    for (int j=0; j<int(f.size()); j++) {
        Word missing = ~f[j];
        if (j+1 == int(f.size())) missing &= (Word(1)<<(modulus%64))-1;
        while (missing) {
            int x = 64*j + __builtin_ctzll(missing);
            ++gaps[x%classes];
            missing &= missing-1;
        }
    }
    return *max_element(gaps.begin(),gaps.end());
}

static void check(int q, const vector<Range>& ranges) {
    constexpr int K = 5, D = 243;
    Word P = 1;
    for (int i=0; i<=q; i++) P *= 3;
    int M = int(P/D);
    Powers p;
    p[0] = 1;
    for (int i=1; i<width; i++) p[i] = 2*p[i-1]%P;
    array<int,D> pos;
    pos.fill(-1);
    for (int j=0; j<width; j++) {
        if (pos[p[j]%D] != -1) throw logic_error("duplicate power modulo 243");
        pos[p[j]%D] = j;
    }

    vector<Test> tests;
    int highest = 0;
    array<int,14> until{};
    for (auto [m,lo,hi] : ranges) {
        for (int h=lo; h<=hi; h++) tests.push_back({m,h});
        for (int i=K; i<=m; i++) until[i] = max(until[i],hi);
        highest = max(highest,m);
    }

    vector<Bits> f(highest+1);
    for (int i=K; i<=highest; i++) f[i].resize((M+63)/64);
    for (int a=1; a<D; a++) {
        if (a%3 == 0) continue;
        for (auto& x : f) fill(x.begin(),x.end(),Word(0));
        for (int b=width-1; b>=width-until[K]; b--) {
            int h = width-b;
            for (int i=min(highest,h); i>K; i--) {
                if (h > until[i]) continue;
                include_rotation(f[i],f[i-1],M,power3(i-K-1)*p[b]%M);
            }
            if (h >= K) seed(f[K],p,b,a,P,pos);
            for (auto& t : tests) if (h == t.h)
                t.largest = max(t.largest,max_missing(f[t.m],M,power3(t.m-K)));
        }
    }
    for (auto& t : tests)
        cout << q << " " << t.m << " " << t.h << " " << t.largest << "\n";
}

int main() {
    check(20,{{9,67,76},{10,57,64},{11,52,56}});
    check(21,{{9,75,81},{10,63,71},{11,55,61},{12,52,55}});
    check(22,{{9,84,88},{10,70,79},{11,61,67},{12,55,60},{13,52,54}});
}
