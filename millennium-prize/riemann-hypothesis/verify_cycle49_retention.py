"""Exact rational identities and extremal examples; not an arithmetic certificate."""
from fractions import Fraction as F
for i in range(-20,21):
    x=F(i,7)
    for j in range(11):
        y=F(j,5)
        s=x*x+y*y
        d=(1+x)**2+y*y
        assert d==1+2*x+s
        # sharp bound with K^2=s (actual tail norm)
        lower=max(d+1-s,F(0))**2/4
        assert (1+x)**2>=lower
assert 1+2*(-1)+2==1
assert (1-1)**2==0
# K=1 sharpness: x=delta/2-1, s=1.
for delta in [F(1,4),F(1),F(2),F(4)]:
    x=delta/2-1
    assert x*x<=1
    assert 1+2*x+1==delta
    assert (1+x)**2==delta*delta/4
print('PASS: rational identities, zero-retention example, K=1 extremizers')
