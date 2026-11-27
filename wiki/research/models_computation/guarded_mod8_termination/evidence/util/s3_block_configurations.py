"""Joint carry/group frequencies and a genuine component-crossing test.

The example counts digit 1 only when its preceding S3 phase is 0.
The exact matrix check allows arbitrary off-diagonal blocks, testing
the prefix-group conjugation used in the general block theorem.
"""
from itertools import permutations
from math import gcd
from pathlib import Path
import json
import random


from support_checks_common import CHECKER, require as need, output_file


perms = list(permutations(range(3)))
index = {p:i for i,p in enumerate(perms)}
identity = index[(0,1,2)]
letters = ((1,0,2), (1,2,0))
mul = [[index[tuple(q[p[i]] for i in range(3))] for q in perms] for p in perms]
inverse = [next(j for j in range(6) if mul[i][j] == identity) for i in range(6)]
digit = [index[p] for p in letters]
trans = [[mul[g][digit[e]] for e in range(2)] for g in range(6)]

D, period = 545747, 545746
carry = -1
bits = []
for i in range(period):
    bit = carry % 2
    bits.append(bit)
    carry = (carry-bit*D)//2
    if carry == -1:
        need(i+1 == period, 'no shorter carry period')
need(carry == -1, 'complete carry cycle')
word = list(reversed(bits))
phase_counts = [[0]*6 for _ in range(3)]
phases = [0,1,2]
for bit in word:
    for start in range(3):
        phase_counts[start][2*phases[start]+bit] += 1
        phases[start] = letters[bit][phases[start]]
group_counts = [0]*12
group = identity
for repeat in range(2):
    for bit in word:
        group_counts[2*group+bit] += 1
        group = trans[group][bit]
need(group == identity, 'two carry periods have identity group product')
need(phases == [0,2,1], 'one-period phase permutation')
need(group_counts == [91204,90711,91204,90711,90834,91081,
                      90834,91081,90835,91081,90835,91081],
     'exact joint group/letter counts')
need(1594323**250 > 2**5151, 'exact rational lower bound on log2(a)')
need(5151*(2*period) > 60000*max(group_counts),
     'every decorated letter has positive replacement drift')


def matmul(A,B):
    size = len(A)
    C = [[0]*size for _ in range(size)]
    for i in range(size):
        for k in range(size):
            if A[i][k]:
                for j in range(size):
                    C[i][j] += A[i][k]*B[k][j]
    return C


size = 9
eye = [[int(i==j) for j in range(size)] for i in range(size)]
diagonal = []
for g in range(6):
    matrix = [[0]*size for _ in range(size)]
    for layer in range(3):
        for p in range(3):
            matrix[3*layer+p][3*layer+perms[g][p]] = 1
    diagonal.append(matrix)
matrices = []
nilpotents = []
for bit in range(2):
    matrix = [row[:] for row in diagonal[digit[bit]]]
    for layer in range(3):
        for later in range(layer+1,3):
            for p in range(3):
                for q in range(3):
                    matrix[3*layer+p][3*later+q] = (p+2*q+layer+later+bit) % 3
    matrices.append(matrix)
    factor = matmul(matrix,diagonal[inverse[digit[bit]]])
    nilpotents.append([[factor[i][j]-eye[i][j] for j in range(size)]
                      for i in range(size)])
factors = []
for g in range(6):
    row = []
    for bit in range(2):
        Z = matmul(matmul(diagonal[g],nilpotents[bit]),diagonal[inverse[g]])
        need(all(x>=0 for line in Z for x in line), 'nonnegative conjugated crossing matrix')
        row.append([[Z[i][j]+eye[i][j] for j in range(size)] for i in range(size)])
    factors.append(row)
checked = 0


def descend(depth, g, direct, unipotent):
    global checked
    need(direct == matmul(unipotent,diagonal[g]), 'exact prefix-group factorization')
    checked += 1
    if depth == 8:
        return
    for bit in range(2):
        descend(depth+1,trans[g][bit],matmul(direct,matrices[bit]),
                matmul(unipotent,factors[g][bit]))


descend(0,identity,eye,eye)
print(json.dumps({'period_group_counts':group_counts,
                  'factorization_words_checked':checked}),flush=True)


def byte_summary(byte, width, start):
    phase = start
    value = 0
    for shift in reversed(range(width)):
        bit = (byte >> shift) & 1
        value += int(bit == 1 and phase == 0)
        phase = letters[bit][phase]
    return value,phase


byte_table = [[byte_summary(byte,8,p) for byte in range(256)] for p in range(3)]


def crossing_value(n):
    data = n.to_bytes((n.bit_length()+7)//8,'big')
    value,phase = byte_summary(data[0],(n.bit_length()-1)%8+1,0)
    for byte in memoryview(data)[1:]:
        amount,phase = byte_table[phase][byte]
        value += amount
    return value,phase


for n in range(1,1024):
    phase = 0
    value = 0
    for bit in bin(n)[2:]:
        value += int(bit == '1' and phase == 0)
        phase = letters[int(bit)][phase]
    need(crossing_value(n) == (value,phase), 'byte crossing counter fidelity')

a,b,m,s,L = 1594323,4301599,20,64,2
R = (2*period)//gcd(m,2*period)
F = 42*R*L
need(m*R % (2*period) == 0, 'all suffixes have the same joint-period class')
r = b*pow(2,-(s+m*R*L),D) % D
z0 = next(r+k*D for k in range(6) if (r+k*D) % 6 == 3)
V = (1 << F)+random.Random(0).getrandbits(F)
z = z0+6*D*V
low = -b*pow(D,-1,1 << s) % (1 << s)
aR,aj = pow(a,R),1
endpoints = []
for j in range(L+1):
    S = s+m*R*(L-j)
    numerator = (aj*z << S)-b
    need(numerator % D == 0, 'integral endpoint')
    n = numerator//D
    need(n > 0 and n % 3 == 1 and n % (1 << s) == low,
         'positive unit endpoint on the cyclically guarded wall')
    result,phase = crossing_value(n)
    endpoints.append({'j':j,'bits':n.bit_length(),'crossing_count':result,'final_phase':phase})
    print(json.dumps(endpoints[-1]),flush=True)
    aj *= aR
need(all(endpoints[j]['crossing_count'] > endpoints[j-1]['crossing_count']
         for j in range(1,L+1)), 'both actual one-crossing gains in this retained test')
out = {'checks':'PASS','group_elements':perms,'period':period,
       'phase_counts_by_start':phase_counts,'one_period_phase_permutation':phases,
       'two_period_group_letter_counts':group_counts,
       'factorization_words_checked':checked,
       'chain':{'L':L,'R':R,'F':F,'s':s,'z0':z0,'seed':0,'endpoints':endpoints}}
output_file('s3_block_configurations.json').write_text(json.dumps(out,indent=2)+'\n')

raise SystemExit(CHECKER.finish())
