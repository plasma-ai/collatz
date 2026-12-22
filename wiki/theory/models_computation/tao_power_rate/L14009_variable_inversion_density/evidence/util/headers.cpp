// Exact header coverage for 1 <= q <= 22 and 1 <= h <= 132.
#include <algorithm>
#include <array>
#include <stdexcept>
#include <string>
#include <thread>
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
constexpr int max_q = 22, width = 132;
using Row = array<int, max_q + 1>;
using Powers = array<Word, width>;

static bool complete(const Bits& a, int M) {
    if (a.back() != (Word(1) << (M%64)) - 1) return false;
    for (size_t i=0; i+1<a.size(); i++) if (a[i] != ~Word(0)) return false;
    return true;
}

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

static void check(int q) {
    const int K = (q <= 18 ? 1 : 5);
    const int D = (K == 1 ? 3 : 243);
    Word P = 1;
    for (int j=0; j<q+1; j++) P *= 3;
    int M = int(P/D);
    Powers p;
    p[0] = 1;
    for (int j=1; j<width; ++j) p[j] = 2*p[j-1]%P;
    array<int,243> pos;
    pos.fill(-1);
    if (K == 5) {
        for (int j=0; j<width; j++) {
            int& slot = pos[p[j]%243];
            if (slot != -1) throw logic_error("duplicate power modulo 243");
            slot = j;
        }
    }

    const int threads = (K == 1 ? 1 : 2);
    vector<Row> out(D);
    auto part = [&](int t) {
        vector<Bits> f(q+1);
        for (int i=K; i<=q; ++i) f[i].resize((M+63)/64);
        for (int a=1+t; a<D; a+=threads) {
            if (a%3 == 0) continue;
            auto& first = out[a];
            first.fill(width+1);
            for (auto& v : f) fill(v.begin(),v.end(),Word(0));
            for (int b=width-1; b>=0; --b) {
                int h = width - b;
                Row add;
                if (q>K) add[K+1] = int(p[b]%M);
                for (int i=K+2; i<=q; ++i) add[i] = 3*add[i-1]%M;
                for (int i=min(q,h); i>K; --i) {
                    if (first[i]<h) continue;
                    if (first[i-1]<h) {
                        first[i] = h;
                        continue;
                    }
                    include_rotation(f[i],f[i-1],M,add[i]);
                    if (complete(f[i],M)) first[i] = h;
                }
                if (K == 1 && p[b]%3 == Word(a)) {
                    Word v = p[b]/3;
                    f[1][v/64] |= Word(1) << (v%64);
                    if (first[1]>h && complete(f[1],M)) first[1] = h;
                }
                if (K == 5 && h >= K) seed(f[5],p,b,a,P,pos);
            }
        }
    };
    vector<thread> pool;
    for (int t=0; t<threads; t++) pool.emplace_back(part,t);
    for (auto& x : pool) x.join();
    cout << q;
    for (int i=1; i<=q; i++) {
        int last = 0;
        for (int a=1; a<D; a++) if (a%3) last = max(last,out[a][i]);
        cout << " " << last;
    }
    cout << endl;
}

int main(int argc,char** argv) {
    int start = (argc > 1 ? stoi(argv[1]) : 1);
    int last = (argc > 2 ? stoi(argv[2]) : max_q);
    if (start<1 || start>last || last>max_q) return 1;
    for (int q=start; q<=last; ++q) check(q);
}
