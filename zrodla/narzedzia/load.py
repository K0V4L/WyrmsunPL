import re,os
R='/tmp/w/g/'
seen=set()
def go(p):
    if p in seen or not os.path.isfile(R+p): return
    seen.add(p)
    t=re.sub(r'(?s)--\[\[.*?\]\]','',open(R+p,errors='ignore').read()); t=re.sub(r'(?m)^\s*--.*$','',t)
    for q in re.findall(r'(?:Load|dofile)\w*\("([^"]+)"',t): go(q)
go('scripts/stratagus.lua'); go('scripts/guichan.lua')
if __name__=='__main__':
    al=[os.path.relpath(os.path.join(r,f),R) for r,d,fs in os.walk(R+'scripts') for f in fs if f.endswith('.lua')]
    print(len(seen),len(al)); print([a for a in al if a not in seen])
