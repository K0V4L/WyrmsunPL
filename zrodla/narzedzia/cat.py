import sys,re,os,json,collections
sys.path.insert(0,'/tmp/w/tools')
import load,ex
R='/tmp/w/g/'
cat=collections.OrderedDict()
def add(s,c):
    s=s.replace("\\'","'")
    if not re.search(r'[A-Za-z]{2}',s): return
    if s not in cat: cat[s]=c
def rd(p): return open(p,encoding='utf8',errors='ignore').read()
# UI
for r,d,fs in os.walk(R+'interface'):
    for f in sorted(fs):
        for v in re.findall(r'qsTr\("((?:[^"\\]|\\.)*)"',rd(os.path.join(r,f))): add(v,'ui')
for r,d,fs in os.walk('/tmp/w/wg/src'):
    if 'third_party' in r: continue
    for f in sorted(fs):
        for v in re.findall(r'(?<!\w)N?_\("((?:[^"\\]|\\.)*)"',rd(os.path.join(r,f))): add(v,'ui')
luas=[p for p in load.seen if p.endswith('.lua')]
for r,d,fs in os.walk(R+'scripts'):
    if 'scenarios' in r or 'map_templates' in r: luas+=[os.path.relpath(os.path.join(r,f),R) for f in fs if f.endswith('.lua')]
for r,d,fs in os.walk(R+'maps'): luas+=[os.path.relpath(os.path.join(r,f),R) for f in fs if f.endswith(('.lua','.smp','.sms'))]
luas=sorted(set(luas)); L={p:re.sub(r'(?m)^\s*--.*$','',rd(R+p)) for p in luas}
for p,t in L.items():
    for v in re.findall(r'(?<!\w)_\("((?:[^"\\\n]|\\.)*)"',t): add(v,'ui')
    if p.endswith('ui.lua'):
        for v in re.findall(r'\bText = "((?:[^"\\\n]|\\.)*)"',t): add(v,'ui')
t=rd(R+'data/defines.txt'); m=re.search(r'(?s)\ntips = \{(.*?)\n\}',t)
for v in re.findall(r'(?m)^\s*"((?:[^"\\]|\\.)*)"',m.group(1)): add(v,'tips')
for p,t in L.items():
    for f in ('AddPlayerObjective','Tip','Event','Message'):
        for v in re.findall(f+r'\([^"\n]*"((?:[^"\\\n]|\\.)*)"',t): add(v,'luamsg')
        if f=='Tip':
            for a,b in re.findall(r'Tip\("([^"]*)", "((?:[^"\\\n]|\\.)*)"',t): add(b,'luamsg')
    for b in re.findall(r'Objectives = \{(.*?)\}',t):
        for v in re.findall(r'"((?:[^"\\]|\\.)*)"',b): add(v,'luamsg')
skipname={'taxons','words','languages','language_families','literary_texts','sites','characters','epithets','cheats','icons','variation_tags','factions','civilization_groups','historical_units','species','dynasties','map_templates','terrain_features','civilizations','deities','worlds'}
for r,d,fs in os.walk(R+'data'):
    top=os.path.relpath(r,R+'data').split('/')[0]
    if top=='literary_texts': continue
    for f in sorted(fs):
        if not f.endswith('.txt') or f in('credits.txt','defines.txt'): continue
        for k,v in re.findall(r'(?m)^\s*(\w+)\s*\+?=\s*"((?:[^"\\]|\\.)*)"',rd(os.path.join(r,f))):
            if k in('text','title','tooltip'): add(v,'dialogue')
            elif k in('hint','description','background','quote','notes','effects_string','requirements_string','build_restrictions_string','objective_string','name','common_name','adjective'):
                if k in('name','common_name','adjective'):
                    add(v,('propername:' if top in skipname else 'name:')+top)
                else: add(v,k+':'+top)
            elif 'objective' in k: add(v,'objective')
            elif re.search(r' .* ',v) and '/' not in v: add(v,'other:'+k)
for p,t in L.items():
    if 'icons' in p or 'editor' in p : continue
    for k,v in re.findall(r'\b(Name|Description|Background|Quote|Hint|Notes|EffectsString|RequirementsString)\s*=\s*"((?:[^"\\\n]|\\.)*)"',t):
        prop=k=='Name' and not re.search(r'/(units|buttons|upgrade|quests|works)|scripts/(units|upgrade|item|spells|abil|traits|buttons|quests|campaigns|unique|elixirs|terrain_types|resources)',p)
        add(v,('propername:' if prop else k.lower()+':')+'lua:'+p.replace('scripts/',''))
    for b in re.findall(r'Text *= *"((?:[^"\\\n]|\\.)*)"',t): add(b,'ui')
if __name__=='__main__':
    json.dump(cat,open('/tmp/w/cat.json','w'),ensure_ascii=False,indent=0)
    c=collections.Counter(); n=collections.Counter()
    for s,k in cat.items():
        k=k.split(':')[0]+(':'+k.split(':')[1] if 'lua' not in k and ':' in k else ':lua' if 'lua:' in k else ''); c[k]+=1;n[k]+=len(s)
    for k in c: print(k,c[k],n[k])
    print(sum(c.values()),sum(n.values()))
