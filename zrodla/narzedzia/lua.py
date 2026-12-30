import os,re,collections
R='/tmp/w/g/'
out=collections.defaultdict(lambda:collections.defaultdict(set))
for base in('scripts','maps'):
  for r,d,fs in os.walk(R+base):
    for f in fs:
      if f.endswith(('.lua','.smp','.sms')):
        p=os.path.join(r,f)
        t=open(p,encoding='utf8',errors='ignore').read()
        t=re.sub(r'(?m)^\s*--.*$','',t)
        for k,v in re.findall(r'\b(Name|Description|Background|Quote|Hint|Text|Tip|Notes|EffectsString|RequirementsString|Objectives)\s*=\s*(?:_\()?"((?:[^"\\\n]|\\.)*)"',t): out[os.path.relpath(p,R)][k].add(v)
        for v in re.findall(r'(?<!\w)_\("((?:[^"\\\n]|\\.)*)"',t): out[os.path.relpath(p,R)]['_'].add(v)
if __name__=='__main__':
  rows=[]
  for p,ks in out.items():
    rows.append((sum(len(s) for v in ks.values() for s in v),p,{k:len(v) for k,v in ks.items()}))
  for r in sorted(rows,key=lambda x:-x[0])[:75]: print(*r)
  print(sum(r[0] for r in rows))
