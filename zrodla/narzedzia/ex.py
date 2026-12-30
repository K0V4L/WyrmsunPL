import os,re,collections,sys
c=collections.defaultdict(set)
R='/tmp/w/g/data'
for r,d,fs in os.walk(R):
    for f in fs:
        if not f.endswith('.txt'): continue
        t=open(os.path.join(r,f),errors='ignore').read()
        for k,v in re.findall(r'(?m)^\s*(\w+)\s*\+?=\s*"((?:[^"\\]|\\.)*)"',t): c[(os.path.relpath(r,R).split('/')[0],k)].add(v)
if __name__=='__main__':
  for (a,k),v in sorted(c.items()):
    if 'file' in k or k in('icon',): continue
    n=sum(map(len,v))
    if n>120: print(a,k,len(v),n,repr(min(v,key=len))[:50],repr(max(v,key=len))[:70])
