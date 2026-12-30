import json,os,re,glob
old=json.load(open('/tmp/w/old/cat.json')); cat=json.load(open('/tmp/w/cat.json'))
ids={s:i for i,s in enumerate(old)}
n=10000
for s in cat:
    if s not in ids: ids[s]=n; n+=1
rev={i:s for s,i in ids.items()}
json.dump(ids,open('/tmp/w/ids.json','w'),ensure_ascii=False)
done={}
for f in glob.glob('/tmp/w/tr/*.txt'):
    for l in open(f):
        i,_,t=l.rstrip('\n').partition('|')
        if i: done[int(i)]=t
B={k:[] for k in 'ABCDEFGHIJ'}
for s,k in cat.items():
    i=ids[s]; h=k.split(':')[0]
    if i in done or '[word:' in s: continue
    if i<10000 and h=='name' and i<=7508: continue
    b={'ui':'A','tips':'B','luamsg':'B','objective':'B','name':'C','effects_string':'D','requirements_string':'D','requirementsstring':'D','build_restrictions_string':'D','notes':'D'}.get(h)
    if h=='other': b='B'
    if h=='hint': b='E' if 'button' in k or 'units' in k else 'G'
    if h=='dialogue': b='H'
    if h=='description':
        b='E' if 'button' in k else 'G' if ('quest' in k or 'campaign' in k or 'achiev' in k) else 'I' if any(x in k for x in('civiliz','deit','world','concept','dynast','faction','species','character')) and 'units' not in k and 'upgrade' not in k and 'works' not in k and 'spells' not in k else 'F'
    if h in('background','quote'): b='J'
    if b: B[b].append((i,s,k))
if __name__=='__main__':
  for b,l in B.items():
    open(f'/tmp/w/b/{b}.txt','w').write('\n'.join(f'{i}|{s}' for i,s,k in l)+'\n'); print(b,len(l),sum(len(s) for i,s,k in l))
