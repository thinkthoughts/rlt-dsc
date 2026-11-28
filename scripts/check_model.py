#!/usr/bin/env python3
"""Independent exact arithmetic models; not C++ correspondence proofs."""
import json
from itertools import permutations

MAX = (1 << 63) - 1

def require(condition, message):
    if not condition:
        raise ValueError(message)

def encode(u):
    require(isinstance(u, bytes) and len(u) <= 64 and b'\0' not in u, 'invalid name')
    chunks = [u[i:i+16] for i in range(0, len(u), 16)] or [b'']
    return [(b'CFA:' if len(chunks)==1 else ('CF%d:' % (i+1)).encode()) + c.ljust(16,b'\0') for i,c in enumerate(chunks)]

def decode(outputs):
    k=len(outputs)
    require(1<=k<=4, 'count')
    prefixes=[b'CFA:'] if k==1 else [('CF%d:' % i).encode() for i in range(1,k+1)]
    require(all(isinstance(x,bytes) and len(x)==20 for x in outputs), 'payload')
    by_prefix={x[:4]:x[4:] for x in outputs}
    require(set(by_prefix)==set(prefixes) and len(by_prefix)==k, 'prefixes')
    chunks=[by_prefix[p].rstrip(b'\0') for p in prefixes]
    require(all(b'\0' not in x for x in chunks), 'embedded NUL')
    require(all(len(x)==16 for x in chunks[:-1]) and (k==1 or len(chunks[-1])>0), 'noncanonical chunks')
    return b''.join(chunks)

def subsidy(h):
    require(1<=h<=257322, 'height outside model')
    return 23226285000000 if h==1 else 13000000 if h<210240 else 6500000

def leaves(lo, hi, depth=0):
    if hi-lo<=10000:
        return [(hi,depth)]
    mid=(lo+hi)//2
    return leaves(lo,mid,depth+1)+leaves(mid,hi,depth+1)

def bound(rate):
    return MAX//(33*rate)

def run():
    counts=0
    for n in range(65):
        for u in (b'a'*n, bytes(1+i%255 for i in range(n)), (b'\xc3\xa9'*33)[:n]):
            enc=encode(u)
            require(len(enc)==max(1,(n+15)//16),'count')
            for order in permutations(enc):
                require(decode(order)==u,'round trip'); counts+=1
    total=sum(subsidy(h) for h in range(1,257323))
    require(total==26265418500000,'subsidy total')
    rates=[]
    for lo,hi,n,d,minimum in [(10000,130000,16,4,17500),(40000,520000,64,6,47500)]:
        ls=leaves(lo,hi); vals={v for v,_ in ls}
        require(len(ls)==len(vals)==n and {x for _,x in ls}=={d} and min(vals)==minimum and max(vals)==hi,'abstract bisection')
        rates.append({'leaves':n,'depth':d,'min':min(vals),'max':max(vals)})
    bounds={str(r):bound(r) for r in (130000,520000)}
    for r in (130000,520000):
        a=bound(r); require(r*a*33<=MAX<r*(a+1)*33,'overflow boundary')
    # Synthetic ledger only, explicit initial supply.
    initial=100; blocks=[(10,2),(0,3),(5,0)]; supply=initial
    for mint,fee in blocks: supply+=mint-fee
    require(supply==initial+sum(m-f for m,f in blocks),'ledger')
    return {'scope':'independent abstract models only','V1_permutations':counts,'V2_subsidy_upper_bound_units':total,'V3_abstract_rates':rates,'V4_bounds':bounds,'V5_synthetic_final_supply':supply}

if __name__=='__main__': print(json.dumps(run(),indent=2,sort_keys=True))
