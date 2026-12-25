// Integer grid for the balanced ternary problem. Run via entry.py.
// Each invocation counts one part after its own 250 initialization passes.
#include <algorithm>
#include <cassert>
#include <charconv>
#include <climits>
#include <cstdio>
#include <cstring>
#include <numeric>
#include <vector>

#ifdef NDEBUG
#error Retain bounds checks
#endif
constexpr int HEIGHT = 40;
using I = long long;
using X = __int128;
using Byte = unsigned char;
using Word = unsigned int;
static_assert(CHAR_BIT == 8 && sizeof(Word) == 4 && sizeof(I) == 8);
constexpr int Q = 16;  // 128 cells per unit, eight per byte.
constexpr int D = 492276, U = 287963, warmup = 250;
static_assert(std::gcd(D,U) == 1);
constexpr I scale = 1LL<<60, ratio = 1152923127974333795LL;
constexpr I denom = 1LL<<58;

Word halfTable[256], upTable[4096], tripleTable[4096];

void init() {
    // An input bit certifies one grid cell. A returned bit requires every
    // input cell meeting the image of its corresponding source cell.
    for (int x=0; x<256; ++x)
        for (int j=0; j<16; ++j)
            halfTable[x] |= ((x>>(j/2)) & 1) << j;
    for (int x=0; x<4096; ++x) {
        for (int j=0; j<8; ++j)
            upTable[x] |= (((x>>(3*j/2)) & 3) == 3) << j;
        for (int j=0; j<4; ++j)
            tripleTable[x] |= (((x>>(3*j)) & 7) == 7) << j;
    }
}

// Bytes [l,r) carry certificates. Both guards of length g are always zero.
struct Band {
    I l=0, r=0, g=0;
    std::vector<Byte> a;
    void reset(I first, I end) {
        assert(0 <= first && first < end && first % Q == 0 && end % Q == 0);
        l=first; r=end; g=1024+r/200000000;
        if (I(a.size())<r-l+2*g) a.resize(r-l+2*g);
        std::memset(a.data(),0,g);
        std::memset(a.data()+(g+r-l),0,g);
    }
    Byte* ptr(I first, I end) {
        if (!r) return nullptr;
        assert(l-g <= first && first < end && end <= r+g);
        return a.data()+(first-l+g);
    }
};

inline Word read4(const Byte* p) {
    Word w;
    std::memcpy(&w,p,4);
    return w;
}
inline Word half(const Byte* p) {
    return halfTable[p[0]] | (halfTable[p[1]]<<16);
}
inline Word up(const Byte* p) {
    // Read six bytes in two triples, ignoring one extra byte per read.
    Word a=read4(p), b=read4(p+3);
    return upTable[a&4095] | (upTable[(a>>12)&4095]<<8)
         | (upTable[b&4095]<<16) | (upTable[(b>>12)&4095]<<24);
}
inline Word triple(const Byte* p) {
    Word v=0;
    for (int j=0; j<4; ++j) {
        Word a=read4(p+3*j);
        v |= (tripleTable[a&4095] | (tripleTable[(a>>12)&4095]<<4)) << (8*j);
    }
    return v;
}

template<bool hasUp, bool hasTriple>
void fill(Byte* dst, I n, const Byte* lo, const Byte* hi, const Byte* tr) {
    for (I i=0; i<n; i+=Q) {
        for (int k=0; k<Q; k+=4) {
            Word v;
            if (Q/4 <= k && k < 3*Q/4) v=hasUp ? up(hi+3*(i+k)/2) : 0;
            else v=half(lo+(i+k)/2);
            if (hasTriple) v |= triple(tr+3*(i+k));
            std::memcpy(dst+i+k,&v,4);
        }
    }
}
void certify(Band& out, Band& lower, Band& upper, Band& three) {
    I l=out.l, r=out.r;
    Byte *dst=out.ptr(l,r), *lo=lower.ptr(l/2,r/2);
    Byte *hi=upper.ptr(3*l/2,3*r/2+1), *tr=three.ptr(3*l,3*r+1);
    if (!lo) std::memset(dst,0,r-l);
    else if (!hi) fill<false,false>(dst,r-l,lo,hi,tr);
    else if (!tr) fill<true,false>(dst,r-l,lo,hi,tr);
    else fill<true,true>(dst,r-l,lo,hi,tr);
    // Mark the target x < 9/8 itself.
    if (l < 9*Q/8) std::memset(dst,255,std::min<I>(r,9*Q/8)-l);
}

// An unmarked cell in a block starting at byte i costs at most 1/(8i)
// in ordinary, unnormalized logarithmic measure.
I cost(Band& out, I l, I r) {
    I s=0;
    for (I i=l; i<r; ) {
        I j=std::min(i+128,r), n=0, k=0;
        Byte* p=out.ptr(i,j);
        for (; k+8<=j-i; k+=8) {
            unsigned long long v;
            std::memcpy(&v,p+k,8);
            n+=64-__builtin_popcountll(v);
        }
        for (; k<j-i; ++k) n+=8-__builtin_popcount(p[k]);
        s+=n*((denom+i-1)/i);
        i=j;
    }
    return s;
}

I number(const char* str) {
    const char* last=str+std::strlen(str);
    I v=0;
    auto result=std::from_chars(str,last,v);
    assert(result.ec==std::errc{} && result.ptr==last);
    return v;
}

struct Range {
    I A, first, end, mass=0, length=0;
    explicit Range(I limit) : A(limit) {
        assert(A>=2048 && A<=(I(1)<<HEIGHT));
        first=A*Q/2; end=A*Q;  // Exactly [A/2,A), in bytes.
    }
    void count(Band& out, I l, I r) {
        l=std::max(l,first); r=std::min(r,end);
        if (l>=r) return;
        mass+=cost(out,l,r);
        length+=r-l;
    }
};

int main(int argc, char** argv) {
    const Byte test[]={1,2,3,4};
    assert(read4(test) == 0x04030201);  // little endian
    init();
    assert(argc==5 && std::strcmp(argv[1],"--part")==0);
    I start=number(argv[2]), stop=number(argv[3]);
    assert(0<=start && start<stop && stop<=D);
    const int begin=int(start), finish=int(stop);
    Range range(number(argv[4]));
    std::vector<Band> prev(HEIGHT+4), curr(HEIGHT+4);
    // The schedule only affects efficiency. The disjoint core intervals count.
    std::vector<I> cut(D+1);
    cut[0]=scale;
    for (int k=1; k<D; ++k) cut[k]=I(X(cut[k-1])*ratio/scale);
    cut[D]=2*scale;
    for (int k=1; k<=D; ++k) assert(cut[k-1]<cut[k]);
    // This permutation keeps many upper and triple images in the previous pass.
    for (int j=begin; j<warmup+finish; ++j) {
        int k=I(j)*(D-U)%D, offset=(k+U>=D);
        for (int h=0; h<HEIGHT; ++h) {
            const I units=I(Q)<<h;
            I l=I(X(cut[k])*units/scale), r=I(X(cut[k+1])*units/scale);
            Band& out=curr[h+1];
            out.reset(std::max<I>(0,(l-l/500000000)/Q-12)*Q,((r+r/500000000)/Q+13)*Q);
            certify(out,curr[h],prev[h+1+offset],prev[h+2+offset]);
            if (j>=warmup+begin) range.count(out,l,r);
        }
        std::swap(prev,curr);
    }
    std::printf("%d %d %lld %lld %lld\n",begin,finish,range.A,range.mass,range.length);
}
