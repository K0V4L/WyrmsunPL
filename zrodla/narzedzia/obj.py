import re,os,sys
sys.path.insert(0,'/tmp/w/tools')
R='/tmp/w/g/data/'
def blocks():
    out=[]
    for r,_,fs in os.walk(R+'quests'):
        for f in sorted(fs):
            p=os.path.join(r,f); L=open(p,encoding='utf8').read().split('\n')
            i=0
            while i<len(L):
                m=re.match(r'^(\s*)(build_units|destroy_units|gather_resource|have_resource|research_upgrade|bring_unit_to_site)\s*=\s*\{\s*$',L[i])
                if m:
                    d={};j=i+1
                    while not re.match(r'^\s*\}',L[j]):
                        k=re.match(r'^\s*(\w+)\s*\+?=\s*(.+?)\s*(#.*)?$',L[j])
                        if k: d.setdefault(k[1],[]).append(k[2].strip('"'))
                        j+=1
                    out.append((os.path.relpath(p,R),i,m[1],m[2],d)); i=j
                i+=1
    return out
names={}
for d in ('unit_classes','unit_types','resources','upgrade_classes','upgrades','sites','characters','factions'):
    for r,_,fs in os.walk(R+d):
        for f in fs:
            t=open(os.path.join(r,f),errors='ignore').read()
            for m in re.finditer(r'(?m)^(\w+) = \{(.*?)^\}',t,re.S):
                n=re.search(r'(?m)^\tname = "([^"]*)"',m[2])
                names.setdefault((d,m[1]),n[1] if n else None)
if __name__=='__main__':
    s=set()
    for b in blocks():
        for k,v in b[4].items():
            if k!='quantity':
                for x in v: s.add((b[3] if k.startswith('unit') else '',k,x))
    from merge import T
    for a,k,x in sorted(s):
        n=names.get(({'unit_class':'unit_classes','unit_type':'unit_types','resource':'resources','upgrade_class':'upgrade_classes','upgrade':'upgrades','site':'sites','settlement':'sites','character':'characters','faction':'factions'}.get(k,k),x))
        print(a,k,x,'|',n,'|',T.get(n))
