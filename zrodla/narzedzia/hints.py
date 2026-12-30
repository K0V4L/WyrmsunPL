import sys,re
sys.path.insert(0,'/tmp/w/tools')
from batch import B
N={'town_hall':'Ratusz','farm':'Farma','stables':'Stajnie','dock':'Przystań','lumber_mill':'Tartak','smithy':'Kuźnia','temple':'Świątynia','infantry':'Piechota','shooter':'Strzelec','priest':'Kapłan','worker':'Robotnik','market':'Targ','barracks':'Koszary','stronghold':'Twierdza','iron_shield':'Żelazna tarcza','bronze_shield':'Tarcza z brązu','ironworking':'Obróbka żelaza','writing':'Pismo'}
A={'town_hall':'ratusz','lumber_mill':'tartak','smithy':'kuźnię','temple':'świątynię','barracks':'koszary','stronghold':'twierdzę','farm':'farmę','stables':'stajnie','dock':'przystań'}
def f(s):
    z=re.sub(r'\[(?:\w+[:.])*?(?:class_unit_type|unit_class|class_upgrade):(\w+)\.name\]',r'{\1}',s)
    m=re.fullmatch(r'Select a \{worker\}, press the Build Structure button and then click on the (?:Build )?(?:\{(\w+)\}|Church) button to build the structure( required for this quest)?\.(.*)',z)
    out=None; rest=''
    if m:
        c=m[1]; nm=N[c] if c else 'Kościół'
        out=f'Zaznacz robotnika, naciśnij przycisk „Wznieś budowlę”, a potem kliknij przycisk „{nm}”, by postawić budynek'+(' potrzebny w tym zadaniu' if m[2] else '')+'.'; rest=m[3].strip()
        if rest.startswith('The {lumber_mill}'): out+=' Tartak daje premię do przetwarzania drewna: z tej samej ilości ściętego drewna otrzymujesz go więcej. Można też do niego znosić drewno.'; rest=''
        elif rest.startswith('The {smithy}'): out+=' Do kuźni można znosić miedź i inne metale.'; rest=''
        elif 'current_cultural_name' in rest: out+=' Postaw ją w pobliżu ratusza w osadzie [site:stockholm.current_cultural_name].'; rest=''
    elif 'Produce Furniture' in z: out='Zaznacz tartak i kliknij przycisk „Wytwarzaj meble”, by robotnicy mogli w nim robić meble. Potem zaznacz robotnika i kliknij tartak prawym przyciskiem, a zacznie przerabiać drewno na meble. Jeśli masz targ, meble będą sprzedawane automatycznie.'
    elif (m:=re.fullmatch(r'Select a \{worker\} and right-click on an? (\w+) deposit to build an? \w+ mine and gather from it\.(.*)',z)):
        g={'iron':('żelaza',),'silver':('srebra','Srebro','srebrem'),'copper':('miedzi','Miedź','miedzią'),'gold':('złota','Złoto','złotem')}[m[1]]
        out=f'Zaznacz robotnika i kliknij prawym przyciskiem złoże {g[0]}, by zbudować kopalnię i rozpocząć wydobycie.'
        if m[2]: out+=f' {g[1]} można też wydobywać, klikając prawym przyciskiem skałę {"ze" if m[1]=="silver" or m[1]=="gold" else "z"} {g[2]}.'
    elif 'quarry stone' in z: out='Zaznacz robotnika i kliknij prawym przyciskiem skałę, ścianę jaskini lub stos kamieni, by wydobywać kamień.'
    elif re.search(r'right-click on a tree',z): out='Zaznacz robotnika i kliknij prawym przyciskiem drzewo'+(' lub stos drewna' if 'pile' in z else '')+', by zbierać drewno.'
    elif (m:=re.fullmatch(r'Select a \{(\w+)\} and click on the \{(\w+)\} button to train the unit\.(.*)',z)):
        out=f'Zaznacz {A[m[1]]} i kliknij przycisk „{N[m[2]]}”, by wyszkolić jednostkę.'
        r=m[3]
        if 'basic military' in r: out+=' To podstawowa jednostka wojskowa.'
        elif 'basic ranged' in r: out+=' To podstawowa jednostka dystansowa.'
        elif 'spellcasting' in r: out+=' Kapłan rzuca czary, które zależą od czczonych bóstw.'
    elif 'player.class_unit_type:town_hall.name] and click' in s: out='Zaznacz ratusz i kliknij przycisk szkolenia, by wyszkolić jednostkę.'
    elif (m:=re.fullmatch(r'Select a \{(\w+)\} and click on the \{(\w+)\} button to research the upgrade\.(.*)',z)):
        out=f'Zaznacz {A[m[1]]} i kliknij przycisk „{N[m[2]]}”, by zbadać ulepszenie.'
        r=m[3]
        if 'armor' in r: out+=' Zwiększa ono pancerz jednostek walczących wręcz.'
        elif 'research speed' in r: out+=' Przyspiesza ono badania w budynkach.'
        elif 'mithril' in r: out+=' Pozwala ono budować na złożach kopalnie żelaza i mithrilu. Dostarczone żelazo i mithril są przeliczane na miedź.'
    elif (m:=re.fullmatch(r'Select a \{temple\} and click on the (\w+) button to worship the deity\.',z)): out=f'Zaznacz świątynię i kliknij przycisk „{m[1]}”, by czcić to bóstwo.'
    elif (m:=re.fullmatch(r'Select a \{town_hall\}, click on the Enact a Law button, and finally click on the (\w+) button to acquire the upgrade\.',z)): out=f'Zaznacz ratusz, kliknij przycisk „Uchwal prawo”, a potem „{ {"Monarchy":"Ustanów monarchię","Serfdom":"Wprowadź poddaństwo"}[m[1]]}”, by zdobyć ulepszenie.'
    if rest: print('REST',rest)
    return out
E1=[]
with open('/tmp/w/tr/hints.txt','w') as o:
    for i,s,k in B['G']:
        if '[' in s:
            t=f(s)
            if t: o.write(f'{i}|{t}\n')
            else: print(i,s)
