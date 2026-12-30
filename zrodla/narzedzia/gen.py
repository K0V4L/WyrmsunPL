import sys,re,json
sys.path.insert(0,'/tmp/w/tools')
import batch
from batch import B,rev,done
name={rev[i].replace('~!',''):t for i,t in done.items() if i in rev}
st={'Damage':'do obrażeń','Fire Damage':'do obrażeń od ognia','Armor':'do pancerza','Food supply':'do zapasu żywności','Food Supply':'do zapasu żywności','Food':'do żywności','HP':'PŻ','Mana':'many','Accuracy':'do celności','Evasion':'do uniku','Speed':'do szybkości','Range':'do zasięgu','Sight':'do wzroku','Research Speed':'do szybkości badań','Backstab Bonus':'do ciosu w plecy','Trade Cost':'do kosztu handlu','Lumber Processing':'do przetwarzania drewna','Copper, Silver and Gold Processing':'do przetwarzania miedzi, srebra i złota','Copper, Silver and Gold Processing Bonus':'do przetwarzania miedzi, srebra i złota','Copper, Silver and Gold processing bonus':'do przetwarzania miedzi, srebra i złota','Iron and Mithril Processing Bonus':'do przetwarzania żelaza i mithrilu','Raiding':'do łupienia','Bonus vs. Buildings':'do obrażeń przeciw budynkom','Bonus vs. Infantry':'do obrażeń przeciw piechocie','Charge Bonus':'do szarży','Hit Points':'punktów życia','Salvage Factor':'do zwrotu z rozbiórki','Copper cost':'do kosztu w miedzi','worker gathering rate':'do tempa zbierania'}
un={'Archers':'łucznicy','archers':'łucznicy','Clerics':'klerycy','Swordsmen':'miecznicy','Axefighters':'topornicy','Miners':'górnicy','Smithies':'kuźnie','Yale Riders':'jeźdźcy yale\'ów','Ballistas':'balisty','Ballista Warships':'okręty z balistą','Ballista Towers':'wieże z balistą','Guards':'gwardziści','Scouts':'zwiadowcy','Towers':'wieże','towers':'wieże','Kregars':'kregarowie','Ritars':'ritarowie','Spearmen':'włócznicy','Eralas':'eralowie','Farms':'farmy','farms':'farmy','Docks':'przystanie','buildings':'budynki',"Carpenter's Shops":'warsztaty cieśli','Impalers':'nabijacze','War Machines':'machiny wojenne','Shamans':'szamani','Lumber Mills':'tartaki','Fugla Forges':'kuźnie Fugla','Horse Riders':'jeźdźcy','ranged units':'jednostki dystansowe','Markets':'targi','Longships':'długie okręty','strongholds':'twierdze','Strongholds':'twierdze','priests':'kapłani','ships':'statki','siege engines':'machiny oblężnicze','Cogs':'kogi','Knights':'rycerze','organic military units':'żywe jednostki wojskowe','cavalry':'kawaleria','infantry':'piechota','guard towers':'wieże strażnicze','Guard Towers':'wieże strażnicze','Bastions':'bastiony','Gryphon Riders':'jeźdźcy gryfów','swordwielders':'miecznicy','melee infantry':'piechota walcząca wręcz','sword infantry':'piechota z mieczami','Skutans':'skutani','Catapults':'katapulty','Warships':'okręty wojenne','horse cavalry':'kawaleria konna','workers':'robotnicy','Clerics':'klerycy'}
sell={'Scrolls and Books':'zwoje i księgi','Broad Axes':'szerokie topory','Great Axes':'wielkie topory','Heater Shields':'tarcze rycerskie','Thrymgjol Shields':'tarcze Thrymgjol','Long Spears':'długie włócznie','Pikes':'piki','Sharp Throwing Axes':'ostre topory do rzucania','Bearded Throwing Axes':'brodate topory do rzucania','Spathas':'spathy','Broad Swords':'szerokie miecze','Long Swords':'długie miecze','Bronze Shields':'tarcze z brązu','Iron Shields':'żelazne tarcze','Barbed Arrows':'strzały z zadziorami','Bodkin Arrows':'strzały z iglicą','Rimmed Shields':'tarcze z obręczą','Embossed Shields':'tarcze wytłaczane','potions and elixirs':'mikstury i eliksiry'}
acc={'Hroptatyr':'Hroptatyra','Thor':'Thora','Loki':'Lokiego','Tyr':'Tyra','Hel':'Hel','Wodanaz':'Wodanaza','Thunraz':'Thunraza','Fraujaz':'Fraujaza','Fraujon':'Fraujon','Tiwaz':'Tiwaza','Haimadala':'Haimadalę','Haljo':'Haljo','Gathaarl':'Gathaarl','Odin':'Odyna','Frey':'Freya','Freyja':'Frei','Heimdall':'Heimdalla','Christianity':'chrześcijaństwo','Wodan':'Wodana','Woden':'Wodena','Thunor':'Thunora','Ziu':'Ziu','Tiw':'Tiwa','Hella':'Hellę','Halja':'Halję'}
gen=dict(acc,Haimadala='Haimadali',Hella='Helli',Halja='Halji',Freyja='Frei')
sp={'Far Sight':'Daleki wzrok','Shocking Grasp':'Porażający dotyk','Slow':'Spowolnienie','Inspire':'Natchnienie','Wither':'Uwiąd','Precision':'Precyzja','Terror':'Przerażenie','Healing':'Leczenie','Blessing':'Błogosławieństwo'}
pr={'Witnesses':'świadkom','Gudjans':'gudjanom','Shamans':'szamanom','Clerics':'klerykom'}
def splitl(s): return [x for x in re.split(r', and |, | and |/',s) if x]
def join(l): return l[0] if len(l)==1 else ', '.join(l[:-1])+' i '+l[-1]
def eff1(s):
    s=s.strip()
    m=re.fullmatch(r'([+-]\d+%?) (.+)',s)
    if m and m[2] in st: return m[1]+' '+st[m[2]]
def eff(s):
    # split into groups "stats for units"
    s=s.strip().rstrip('.')
    parts=re.split(r'(?: and |, )(?=[+-]\d)',s); out=[];cur=[]
    for p in parts:
        m=re.fullmatch(r'(.+?) for (.+)',p)
        if m:
            e=eff1(m[1]); us=[un.get(u) for u in splitl(m[2])]
            if not e or None in us: return None
            cur.append(e); u=join(us); out.append(u[0].upper()+u[1:]+': '+join(cur)); cur=[]
        else:
            e=eff1(p)
            if not e: return None
            cur.append(e)
    if cur: out.append(join(cur))
    return '; '.join(out)
def req(s):
    parts=re.split(r'(, | and |/| or )',s); o=''
    for p in parts:
        if p in(', ','/'): o+=p
        elif p==' and ': o+=' i '
        elif p==' or ': o+=' lub '
        elif p in name: o+=name[p][0].lower()+name[p][1:] if o and p not in('Loki','Thor','Tyr') else name[p]
        elif p in('Loki','Thor','Tyr','Gathaarl','Odin'): o+={'Odin':'Odyn'}.get(p,p)
        else: return None
    return o
def sent(s):
    s=s.strip()
    m=re.fullmatch(r"Choose (\w+) as (?:a|your|your hero's) (major|minor) deity( for your hero)?",s)
    if m:
        h=" swojego bohatera" if 'hero' in s else ''
        return f"Wybierz {acc[m[1]]} jako {'główne' if m[2]=='major' else 'pomniejsze'} bóstwo{h}"
    m=re.fullmatch(r"Choose Christianity as your (hero's )?religion",s)
    if m: return 'Wybierz chrześcijaństwo jako religię'+(' swojego bohatera' if m[1] else '')
    if s=='Allows new magic affixes for items sold at the Market': return 'Nowe magiczne właściwości przedmiotów na targu'
    m=re.fullmatch(r'Allows (.+) to be sold at the Market',s)
    if m and m[1] in sell: return 'Pozwala sprzedawać na targu '+sell[m[1]]
    m=re.fullmatch(r'(.*?)(?:,| and)? ?enables (.+?) spells? for (\w+)',s)
    if m:
        a=''
        if m[1]:
            a=eff(m[1])
            if not a: return None
            a+='; '
        t='udostępnia '+pr[m[3]]+(' czary ' if ' and ' in m[2] else ' czar ')+' i '.join(sp[x] for x in m[2].split(' and '))
        return a+t if a else t[0].upper()+t[1:]
    m=re.fullmatch(r'Incompatible with (.+)',s)
    if m:
        x=m[1]
        if x=='any pagan deities': return 'Wyklucza bóstwa pogańskie'
        civ='Frankish, Gothic' in x; chr_='Christianity' in x
        if civ: x=x.split('and with')[1]
        gods=[w for w in re.findall(r'[A-Z]\w+',x) if w in gen and w!='Christianity']
        o='Wyklucza się z wyborem '+join([gen[g] for g in gods]).replace(' i ',' lub ') if gods else None
        if x in('Svinfylking','Shield Wall'): return 'Wyklucza się z: '+{'Shield Wall':'Mur tarcz'}.get(x,x)
        if not o: return None
        if chr_: o=o.replace('wyborem ','chrześcijaństwem oraz wyborem ')
        if civ: o='Niedostępne dla Franków, Gotów, Swebów i Teutonów. '+o
        return o
    return eff(s)
def hint(s):
    s=s.replace('~!','')
    for a,b in(('Learn ','Naucz się: '),('Research ','Zbadaj: '),('Upgrade to ','Awans: '),('Develop ','Rozwiń: ')):
        if s.startswith(a):
            n=s[len(a):]
            t=name.get(n) or man.get(n)
            if t: return b.replace('Awans','Ulepsz do' if ('Tower' in n) else 'Awans')+t
    if s.startswith('Worship ') and s[8:] in acc: return 'Czcij '+acc[s[8:]]
man={'Great Axe':'Wielki topór','Broad Sword':'Szeroki miecz','Critical Strike':'Cios krytyczny','Leadership Aura':'Aura przywództwa','Ethereal Vision':'Eteryczny wzrok','Broadhead Ballista Bolt':'Bełt z szerokim grotem','Penetrating Ballista Bolt':'Bełt przebijający','Granite Catapult Projectile':'Granitowy pocisk do katapulty','Metal Catapult Projectile':'Metalowy pocisk do katapulty','Druhtana':'Druhtana','House Burning':'Palenie domów','Holmgang':'Holmgang','Furor Teutonicus':'Furor Teutonicus','Chevauchée':'Chevauchée','Svinfylking':'Svinfylking','Spatha':'Spatha','Adal':'Adal','Ritar':'Ritar','Heriro':'Heriro','Kuni':'Kuni','Truhtin':'Truhtin','Hersir':'Hersir','Precision':'Precyzja','Scouting':'Zwiad','Catapult Tower':'Wieża z katapultą'}
name.update({k:v for k,v in {'Yale Pen':"zagroda yale'ów",'Sharp Throwing Axe':'Ostry topór do rzucania','Any Deity':'dowolne bóstwo','Smithy':'Kuźnia','Loki':'Loki','Frey':'Frey'}.items()})
name.update({k:v for k,v in man.items() if k not in name})
name['Catapult Granite Projectile']='granitowy pocisk do katapulty'
res={};left=[]
for i,s,k in B['D']+B['E']:
    t=None; z=s
    if k.startswith('req'): t=req(s)
    elif k.startswith('eff'): t=eff(s)
    elif k.startswith('hint'): t=hint(s)
    else:
        ss=[sent(x) for x in re.split(r'(?<!vs)\. ',s.rstrip('.'))]
        if None not in ss: t='. '.join(ss)+'.'
    if t: res[i]=t
    else: left.append((i,s))
if __name__=='__main__':
    open('/tmp/w/tr/DE.txt','w').write(''.join(f'{i}|{t}\n' for i,t in res.items()))
    print(len(res),len(left)); print('\n'.join(f'{i}|{s}' for i,s in left))
