"""Exact comparisons from the cover relations and from marked boundaries."""
from itertools import product, permutations
from math import comb, factorial
from collections import Counter
from functools import lru_cache

def covers(w):
    edges = [(1,0), (2,0), (3,1), (3,2)]
    for j,u in enumerate(w,1):
        right = (u=='R') if j==1 else (w[j-2]==u)
        edges.extend([(2*j+3,2*j+1), (2*j+3,2*j+2), (2*j+2,2*j-1+right)])
    return edges

def add(a,b):
    c = [0]*max(len(a),len(b))
    for i,v in enumerate(a): c[i] += v
    for i,v in enumerate(b): c[i] += v
    return c

def mul(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): c[i+j] += u*v
    return c

@lru_cache(None)
def ideals(w):
    d = 4+2*len(w)
    pred = [0]*d
    for i,j in covers(w): pred[j] |= 1<<i
    sets, seen = [0], {0}
    for I in sets:
        for j in range(d):
            J = I|(1<<j)
            if pred[j]&~I == 0 and J not in seen:
                sets.append(J)
                seen.add(J)
    # The m successive differences of a strict chain are the m nonempty fibers.
    a = {0:1}
    counts = [0]
    for m in range(1,d+1):
        a = {J:sum(v for I,v in a.items() if I!=J and I&J==I) for J in sets}
        counts.append(a[(1<<d)-1])
    # Multiply the series by (1-z)^(d+1), through numerator degree d.
    L = [sum(c*comb(t+1,m) for m,c in enumerate(counts)) for t in range(d+1)]
    h = mul(L,[(-1)**j*comb(d+1,j) for j in range(d+2)])[:d+1]
    assert not any(h[len(w)+2:])
    return counts,h[:len(w)+2]

@lru_cache(None)
def peaks(r):
    if r==0: return [1,1]
    def extend(a,b,up,k):
        if a==b==r:
            p[k] += 1
            return
        if a<r: extend(a+1,b,True,k)
        if a>b: extend(a,b+1,False,k+int(up))
    p = [0]*(r+1)
    extend(0,0,False,0)
    return p

def blocks(w):
    # The first block spans levels 0 through r. Recurse beyond the cut.
    @lru_cache(None)
    def expand(i):
        if i==len(w)+1: return [1]
        h = [0]
        for r in range(len(w)-i+1):
            if r>1 and w[i+r-1]!=w[i+r-2]: break
            h = add(h,mul(peaks(r),expand(i+r+1)))
        return h
    return expand(0)

def alt(m):
    return [1] if m==0 else blocks(('LR'*m)[:m-1])

def scaled(h,d):
    # Ordinary coefficients multiplied by d!.
    a = [0]
    for i,c in enumerate(h):
        b = [c]
        for k in range(1,d+1): b = mul(b,[k-i,1])
        a = add(a,b)
    return a

def mixed():
    # Boolean inversion of the independent h* table for all agreement sets.
    nonzero = tested = 0
    for n in range(1,8):
        h = []
        for mask in range(1<<(n-1)):
            w = 'L'
            for i in range(n-1):
                w += w[-1] if mask>>i & 1 else ('L' if w[-1]=='R' else 'R')
            h.append(ideals(w)[1])
        for i in range(n-1):
            for mask in range(1<<(n-1)):
                if mask>>i & 1:
                    h[mask] = [x-y for x,y in zip(h[mask],h[mask^(1<<i)])]
        for v in h:
            tested += 1
            assert v==v[::-1] and min(v)>=0
            if any(v):
                nonzero += 1
                d = 2*n+4
                # 4/5 < log(5)/2, so this includes every asserted degree.
                assert min(scaled(v,d)[(4*d+4)//5:])>0
    print('Boolean coefficients, lengths 1 to 7:',tested,'nonzero:',nonzero)


def descent_sets(w):
    """List linear extensions directly, recording every descent position."""
    d = 4+2*len(w)
    pred = [0]*d
    for i,j in covers(w): pred[j] |= 1<<i
    dist = Counter()
    def visit(mask,last,k,desc):
        if k==d:
            dist[desc] += 1
            return
        for j in range(d):
            if (mask>>j)&1 or pred[j]&~mask: continue
            visit(mask|(1<<j),j,k+1,desc|((j>last)<<k))
    visit(0,d,0,0)
    return dist

def refined():
    tested = nonzero = 0
    for n in range(1,6):
        rows = []
        for mask in range(1<<(n-1)):
            w = 'L'
            for i in range(n-1):
                w += w[-1] if mask>>i & 1 else ('L' if w[-1]=='R' else 'R')
            dist = descent_sets(w)
            assert sum(dist.values())==ideals(w)[0][-1]
            rows.append(dist)
        for i in range(n-1):
            for mask in range(1<<(n-1)):
                if mask>>i & 1: rows[mask].subtract(rows[mask^(1<<i)])
        for dist in rows:
            assert min(dist.values())>=0
            tested += 1
            nonzero += int(any(dist.values()))
    print('Descent-set expansions, lengths 1 to 5:',tested,'nonzero:',nonzero)

def all_differences():
    """Compute iterated differences directly from counts of chains of ideals."""
    tested = zeros = critical = 0
    for n in range(2,9):
        d = 2*n+4
        rows = {}
        for bits in product((0,1), repeat=n-1):
            w = 'L'
            for bit in bits:
                w += w[-1] if bit else ('R' if w[-1]=='L' else 'L')
            rows[bits] = ideals(w)[1]
        # 2 marks an index to be differenced. The other entries stay fixed.
        for pat in product((0,1,2),repeat=n-1):
            S = [i for i,x in enumerate(pat) if x==2]
            if not S: continue
            tested += 1
            h = [0]*(n+2)
            for assignment in product((0,1),repeat=len(S)):
                bits = list(pat)
                for i,x in zip(S,assignment): bits[i] = x
                sign = (-1)**assignment.count(0)
                h = [x+sign*y for x,y in zip(h,rows[tuple(bits)])]
            pairs = list(zip(S,S[1:]))
            obstruction = any(j-i==2 and pat[i+1]==0 for i,j in pairs)
            assert (not any(h)) == obstruction
            if obstruction:
                zeros += 1
                continue
            assert h==h[::-1] and min(h)>=0
            shift = sum(j-i>=3 for i,j in pairs)
            ordinary = scaled(h,d)
            assert min(ordinary[(4*d+4)//5:])>0
            moved = [sum(comb(j,k)*shift**(j-k)*ordinary[j]
                         for j in range(k,d+1)) for k in range(d+1)]
            assert moved[0]>=0 and min(moved[1:])>0
            if S==list(range(0,n-1,3)) and n==3*len(S)-1 and 1 not in pat:
                assert h==[0]*len(S)+[comb(len(S),i) for i in range(len(S)+1)]+[0]*len(S)
                assert all(sum(a*t**k for k,a in enumerate(ordinary))==0
                           for t in range(shift+1))
                if n==5: assert ordinary[1]*12012 == -47*factorial(14)
                critical += 1
            if len(S)==1:
                for extra in (1,2,3):
                    assert min(scaled(h,d+extra)[1:])>0
    assert (tested,zeros,critical)==(3025,504,3)
    print('Nonempty differences through length 8:',tested,'zero:',zeros,
          'sharpness examples:',critical)


def main():
    all_differences()
    refined()
    mixed()
    words = swaps = 0
    for n in range(8):
        for seq in product('LR',repeat=n):
            w = ''.join(seq)
            a,h = ideals(w)
            assert h==blocks(w)
            words += 1
            for j in range(2,n+1):
                if w[j-2]==w[j-1]: continue
                v = w[:j-1]+w[j-1:].translate(str.maketrans('LR','RL'))
                b,g = ideals(v)
                gap = [y-x for x,y in zip(h,g)]
                bound = mul([0,1,1],mul(alt(j-2),alt(n-j)))+[0]
                assert len(gap)==len(bound) and all(x>=y for x,y in zip(gap,bound))
                tight = all(abs(i-j)==2 for i in range(2,n+1) if w[i-2]==w[i-1])
                assert (gap==bound)==tight
                left,right = j-2,j-1
                while left>0 and w[left-1]==w[left]: left -= 1
                while right+1<n and w[right+1]==w[right]: right += 1
                ab = (j-1-left)*(right-j+2)
                assert gap[1]==ab and a[:2]==b[:2]
                d = 2*n+4
                for m in range(2,d+1):
                    assert b[m]-a[m]>=ab*comb(d-2,m-2)
                assert all(x>0 for x in scaled(gap,2*n+4)[1:])
                swaps += 1
    print('Words of lengths 0 to 7:',words,'unequal cuts:',swaps)
    for w in ('RL','RR'):
        c,h = ideals(w)
        edges = covers(w)
        assert sum(all(p[i]<p[j] for i,j in edges) for p in permutations(range(8)))==c[-1]
        print(w,'surjections for m=1,...,8:',c[1:],'h*:',h)
    diff = [b-a for a,b in zip(scaled(ideals('RL')[1],8),scaled(ideals('RR')[1],8))]
    expected = [6,2]
    for j in range(7): expected = mul(expected,[j,1])
    assert expected==diff
    print('8! times the difference, ascending powers:',diff)

if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable Python assertions.')
    main()
