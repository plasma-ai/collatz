// Count available residues of each prescribed digit modulo 3 for j high marks.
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
constexpr int width = 81;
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

constexpr int power3(int i) { return i ? 3*power3(i-1) : 1; }

static void check(int q, int highest) {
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

    uint64_t coverage[16][width+1][3] = {}, paired[16][width+1][3]={};
    Bits shifted((M+63)/64);
    vector<Bits> f(highest+1);
    for (int i=K; i<=highest; i++) f[i].resize((M+63)/64);
    for (int a=1; a<D; a++) {
        if (a%3 == 0) continue;
        for (auto& x : f) fill(x.begin(),x.end(),Word(0));
        for (int b=width-1; b>=0; b--) {
            int h = width-b;
            for (int i=min(highest,h); i>K; i--) {
                if (h > 70 && i>11 || h>64 && i>12 || h>58 && i>13) continue;
                include_rotation(f[i],f[i-1],M,power3(i-K-1)*p[b]%M);
            }
            if (h >= K) seed(f[K],p,b,a,P,pos);
            if (h==54 || h==58 || h==64 || h==70 || h==81) {
                for (int i=max(K,q-14); i<=highest; ++i) {
                    if (h>70 && i>11 || h>64 && i>12 || h>58 && i>13) continue;
                    uint64_t total=0;
                    for (auto x:f[i]) total+=__builtin_popcountll(x);
                    coverage[i][h][a%3]+=total;
                    fill(shifted.begin(), shifted.end(),Word(0));
                    include_rotation(shifted,f[i],M,M/3);
                    total=0;
                    for (size_t j=0;j<shifted.size();j++)
                        total+=__builtin_popcountll(shifted[j]|f[i][j]);
                    paired[i][h][a%3]+=total;
                }
            }
        }
    }
    for (int i=max(K,q-14); i<=highest; ++i)
        for (int h: {54,58,64,70,81})
            if (coverage[i][h][1]) cout << q << " " << i << " " << h << " " << min(coverage[i][h][1],coverage[i][h][2]) << " " << min(paired[i][h][1],paired[i][h][2]) << "\n";
    cout.flush();
}
int main(int argc, char** argv) {
  for (int i=1;i<argc;i++) {
    int q=atoi(argv[i]);
    check(q,min(q,q>=20?13:9));
  }
}
