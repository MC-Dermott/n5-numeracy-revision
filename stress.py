import random, sys, traceback, collections
sys.dont_write_bytecode = True
from n5n.registry import TOPICS
from n5n.kit import Skip
random.seed(1)
bad=collections.Counter(); ok=collections.Counter()
for unit,name,levels in TOPICS:
    for lname,fn in levels:
        for i in range(200):
            try:
                q=fn()
                if q is None: bad[(name,lname,'None')]+=1; continue
                ok[(name,lname)]+=1
            except Skip: pass
            except Exception as e:
                bad[(name,lname,type(e).__name__+': '+str(e)[:80])]+=1
                if bad[(name,lname,type(e).__name__+': '+str(e)[:80])]==1: traceback.print_exc(limit=-2)
for k,v in bad.items(): print('BAD',k,v)
print(len(ok),'skills ok;', sum(ok.values()), 'errors:', sum(bad.values()))
for (n,l),c in ok.items():
    if c<100: print('low yield',n,l,c)
