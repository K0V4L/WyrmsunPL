import sys,re,json
sys.path.insert(0,'/tmp/w/tools')
import gen
from gen import eff,sent,un
cat=json.load(open('/tmp/w/cat.json')); ids=json.load(open('/tmp/w/ids.json'))
tr={}
for f in 'A B C DE DE2 F1 F2 G hints I J H'.split():
    for n,l in enumerate(open(f'/tmp/w/tr/{f}.txt')):
        i,p,t=l.rstrip('\n').partition('|')
        if i.isdigit(): tr[int(i)]=t
        elif i: print('BAD LINE',f,n+1,l[:60])
un['Catapult Towers']='wieże z katapultą'
un['Warships']='okręty wojenne'
prob=[]
def hot(s,t):
    m=re.search(r'~!(.)',s)
    if not m or '~!' in t: return t
    c=m[1]
    k=re.search(re.escape(c),t,re.I)
    # nie wstawiaj w środku ~< ~>
    if k and c.isalpha(): return t[:k.start()]+'~!'+t[k.start():]
    return f'{t} (~!{c})'
T={}
for s,i in ids.items():
    if i not in tr or s not in cat: continue
    t=tr[i]
    if not t.strip(): prob.append((i,'EMPTY',s));continue
    m=re.search(r'\\n\\nEffects?: (.*)$',s)
    if m and 'Efekt' not in t:
        ss=[sent(x) for x in re.split(r'(?<!vs)\. ',m[1].rstrip('.'))]
        if None in ss: prob.append((i,'EFF',m[1]))
        else: t+='\\n\\nEfekt: '+'. '.join(ss)+'.'
    t=hot(s,t)
    T[s]=t
    fs=lambda x:re.findall(r'%[-0-9.]*[a-zA-Z%]',x)
    if fs(s)!=fs(t) and cat[s]!='name:': 
        if '%' in s and re.search(r'%[-0-9.]*[sdlu]',s): prob.append((i,'FMT',s+' => '+t))
    tags=lambda x:sorted(re.findall(r"<[^>~]*[^~]>",x))
    if tags(s)!=tags(t): prob.append((i,'TAG',s[:150]+' => '+t[:150]))
    if s.count('~<')!=t.count('~<') or t.count('~<')!=t.count('~>'): prob.append((i,'~<',s[:100]+' => '+t[:100]))
    if sorted(re.findall(r'\[[^\]]*\]',s))!=sorted(re.findall(r'\[[^\]]*\]',t)): prob.append((i,'TPL',s[:200]+' => '+t[:200]))
    if re.search(r'(?<!\\)"',t) or re.search(r'\\[^nt"\\r]',t): prob.append((i,'ESC',t[:100]))
    if s.count('\\n')!=t.count('\\n'): prob.append((i,'NL',f"{s.count(chr(92)+'n')} {t.count(chr(92)+'n')} "+s[:80]))
    if (s[:1]==' ')!=(t[:1]==' ') or (s[-1:]==' ')!=(t[-1:]==' '): prob.append((i,'SP',repr(s[:50])+repr(t[:50])))
if __name__=='__main__':
    print(len(T)); 
    for p in prob: print(*p)
