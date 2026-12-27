"""Finite algebra and discretization checks, with deterministic seeds."""
import random,math,cmath
from collections import defaultdict
rng=random.Random(97168)
for step in range(2000):
    T=10**rng.uniform(0,3)
    x=[rng.uniform(-4,4) for _ in range(rng.randrange(2,13))]
    p=[rng.random() for _ in x]
    p=[t/sum(p) for t in p]
    m=sum(s*t for s,t in zip(x,p))
    x=[t-m for t in x]
    bins=defaultdict(float)
    for s,t in zip(x,p):
        bins[math.floor(T*s)]+=abs(s)*t
    l=h=err=positive=0
    for i,s in enumerate(x):
        for j,t in enumerate(x):
            d=s-t
            val=T if d==0 else (1-cmath.exp(-1j*T*d))/(1j*d)
            wt=p[i]*p[j]*abs(val)**2
            l+=wt*s*t
            h+=wt*(s+t)**2/4
            positive+=wt*abs(s*t)
            fac=math.copysign(math.sqrt(abs(s*t)),s) if s*t>0 else 0
            err+=wt*((s+t)/2-fac)**2
    cov=sum(q*cmath.exp(-1j*T*t) for t,q in zip(x,p))
    assert abs((h-l)-(1-abs(cov)**2)/2) < 1.e-7
    assert err<=1+1.e-8 and -1.e-8<=positive-l<=2+1.e-8
    square=T*T*sum(t*t for t in bins.values())
    assert .91*square <= positive+1.e-8 and positive<=20*square+1.e-8
print('2000 spectral grids passed')
for j in range(1,1000):
    a=j/1000
    scale=a/(1-a)
    assert abs(1/(1+2*scale)-(1-a)/(1+a))<1.e-12
    assert (1+2*scale)**2/(1+4*scale)>1
print('999 independent-scale moment checks passed')
