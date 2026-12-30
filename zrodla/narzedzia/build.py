import sys,re,os,json,hashlib
sys.path.insert(0,'/tmp/w/tools')
from merge import T,cat,ids,tr
from gen import un,man
import obj
G='/tmp/w/g/'; OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/w/out/'
os.makedirs(OUT,exist_ok=True)
rd=lambda p:open(p,encoding='utf8').read()
kv={}
for f in ('N.kv','V.kv'):
    for l in open('/tmp/w/tr/'+f,encoding='utf8'):
        a,_,b=l.rstrip('\n').partition('=')
        if a: kv[a.replace('"','\\"')]=b.replace('"','\\"')
P=dict(T)
for a,b in kv.items(): P[a]=b
for a,b in man.items(): P.setdefault(a,b)
P['__wyrmsun_pl__']='1'
# dotychczasowe wpisy z wyr-pl.po, których nie zastępuje nowe tłumaczenie
old=rd(G+'translations/wyr-pl.po'); n=0
for m in re.finditer(r'(?m)^msgid ((?:"(?:[^"\\]|\\.)*"\s*)+)\r?\nmsgstr ((?:"(?:[^"\\]|\\.)*"\s*)+)',old.replace('\r','')):
    a,b=(''.join(re.findall(r'"((?:[^"\\]|\\.)*)"',x)) for x in m.groups())
    if a and b and a not in P: P[a]=b;n+=1
print('stare wpisy zachowane',n)
def q(s,w=900):
    if len(s.encode())<w: return f'"{s}"'
    parts=[];cur=''
    for tok in re.findall(r'\\.|[^\\\s]+|\s',s):
        if len((cur+tok).encode())>w: parts.append(cur);cur=''
        cur+=tok
    parts.append(cur); return '""\n'+'\n'.join(f'"{p}"' for p in parts)
po='msgid ""\nmsgstr ""\n"Project-Id-Version: Wyrmsun 5.3.6\\n"\n"Language: pl\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n'
for a,b in P.items():
    assert not re.search(r'(?<!\\)(?:\\\\)*"',a) and '\n' not in a+b,a
    a2=a.replace("\\'","'"); assert not re.search(r'\\[^nrt"\\]',a2+b),(a,b)
    po+=f'\nmsgid {q(a2)}\nmsgstr {q(b)}\n'
open(OUT+'wyr-pl.po','w',encoding='utf8').write(po)
print('po',len(P),len(po))
# pl.js
pl=dict(un,Thieves='złodzieje',Dwarves='krasnoludy',Elves='elfy',Priests='kapłani',Shooters='strzelcy',Infantry='piechota',Cavalry='kawaleria',Heroes='bohaterowie',Workers='robotnicy',Wolves='wilki',Caravans='karawany',Shipwrights='szkutnicy')
js=rd('/tmp/w/tools/pl.js').replace('@PLURALS@',json.dumps(pl,ensure_ascii=False,indent='\t'))
open(OUT+'pl.js','w',encoding='utf8').write(js)
# tabela tekstów do podmiany w danych
OKC=('tips','luamsg','objective','effects_string','effectsstring','requirements_string','requirementsstring','build_restrictions_string','notes','description','background','quote','hint','dialogue','other')
rows=[]
for s,t in T.items():
    h=cat[s].split(':')[0]
    if h in OKC and s!=t and ids[s]!=948 and not s.startswith('- '):
        assert '\t' not in s+t; rows.append((s,t))
rows=[r for r in rows if r[0] not in ("only","true","false")]  # wartosci sterujace w ui.lua
# dialogi i cele kampanii ze skryptow lua (tr/L*.tsv: oryginal, tlumaczenie)
import glob
L={}
for f in sorted(glob.glob('/tmp/w/tr/L*.tsv')):
    for l in rd(f).splitlines():
        a,b=l.split('\t'); L[a.replace("\\'","'")]=b
rows=[(a,b,'') for a,b in rows if a not in L]+[(a,b,'\tk' if len(a.split())<4 else '') for a,b in L.items()]
open(OUT+'teksty.tsv','w',encoding='utf8').write(''.join(f'{a}\t{b}{k}\n' for a,b,k in sorted(rows)))
print('teksty',len(rows))
# zmiany wierszowe
E={}
def edit(f,i,old,new): E.setdefault(f,[]).append((i,old,new))
# cele zadań
A={'dock':('przystań','przystanie'),'farm':('farmę','farmy'),'infantry':('żołnierza piechoty','żołnierzy piechoty'),'lumber_mill':('tartak','tartaki'),'priest':('kapłana','kapłanów'),'shooter':('strzelca','strzelców'),'smithy':('kuźnię','kuźnie'),'stables':('stajnie','stajnie'),'temple':('świątynię','świątynie'),'town_hall':('ratusz','ratusze'),'worker':('robotnika','robotników'),'unit_dwarven_stronghold':('twierdzę','twierdze'),'unit_dwarven_town_hall':('miodosytnię','miodosytnie'),'unit_germanic_temple':('świątynię','świątynie'),'unit_yale_hunting_lodge':("chatę łowców yale'ów","chaty łowców yale'ów"),'unit_wolf':('wilka','wilki')}
TRAIN={'infantry','priest','shooter','worker'}
RES={'copper':'miedź','furniture':'meble','gold':'złoto','iron':'żelazo','lumber':'drewno','silver':'srebro','stone':'kamień'}
UP={'upgrade_deity_thor':'Czcij Thora','upgrade_deity_tyr':'Czcij Tyra','upgrade_monarchy':'Ustanów monarchię','upgrade_serfdom':'Wprowadź poddaństwo','bronze_shield':'Zbadaj: Tarcza z brązu','iron_shield':'Zbadaj: Żelazna tarcza','ironworking':'Zbadaj: Obróbka żelaza','writing':'Zbadaj: Pismo'}
SITE={'malmo':'Malmö','stockholm':'Sztokholm','visby':'Visby','shorbear_hold':'Warownia Shorbear','haapsalu':'Haapsalu'}
CH={'fiolner_yngling':'Fiolnera','svegdir_yngling':'Svegdira','thialfi':'Thialfiego'}
nobj=0
for f,i,ind,k,d in obj.blocks():
    if 'objective_string' in d: continue
    qn=int(d.get('quantity',['1'])[0]); us=d.get('unit_class',[])+d.get('unit_type',[]); s=None
    if k in('build_units','destroy_units') and us and all(u in A for u in us) and 'unit_types' not in d:
        w=' lub '.join(A[u][qn>1] for u in us)
        s=('Zabij ' if k[0]=='d' else 'Wyszkol ' if us[0] in TRAIN else 'Zbuduj ')+w
        if 'settlement' in d: s+=' ('+SITE[d['settlement'][0]]+')'
    elif k=='gather_resource': s=f"Zbierz {RES[d['resource'][0]]}: {qn}"
    elif k=='have_resource': s=f"Zgromadź {RES[d['resource'][0]]}: {qn}"
    elif k=='research_upgrade': s=UP[(d.get('upgrade')or d['upgrade_class'])[0]]
    elif k=='bring_unit_to_site': s=f"Doprowadź {CH[d['character'][0]]} do celu: {SITE[d['site'][0]]}"
    if not s: print('cel pominięty',f,k,d); continue
    L=rd(G+'data/'+f).split('\n'); edit('data/'+f,i,L[i],L[i]+f'\\n{ind}\tobjective_string = "{s}"'); nobj+=1
print('cele',nobj)
# defines
L=rd(G+'data/defines.txt').split('\n')
i=[n for n,l in enumerate(L) if re.match(r'\s*translations = \{',l)][0]
edit('data/defines.txt',i,L[i],L[i]+'\\n\tpl = "Polski"')
# QML
I=G+'interface/'
def rep(f,pairs):
    t=L=rd(I+f).split('\n')
    for a,b in pairs:
        hit=[n for n,l in enumerate(L) if a in l]
        assert hit,(f,a)
        for n in hit:
            new=L[n].replace(a,b); prev=[e for e in E.get('interface/'+f,[]) if e[0]==n]
            assert not prev,(f,a)
            edit('interface/'+f,n,L[n],new)
rep('Main.qml',[('import QtQuick.Window 2.12','import QtQuick.Window 2.12\\nimport "pl.js" as Pl'),('	function highlight(text) {','	function tl(text) {\\n\t\treturn Pl.tl(text)\\n\t}\\n\t\\n\tfunction highlight(text) {'),
 ('year_suffix = "AD"','year_suffix = Pl.on() ? "n.e." : "AD"'),('year_suffix = "BC"','year_suffix = Pl.on() ? "p.n.e." : "BC"'),('toLocaleString(Qt.locale("en_US")','toLocaleString(Qt.locale(Pl.on() ? "pl_PL" : "en_US")')])
rep('Viewport.qml',[('			text: ToolTip.toolTip.text','			text: tl(ToolTip.toolTip.text)')])
rep('ScrollableTextArea.qml',[('format_text(text_area_item.text)','format_text(tl(text_area_item.text))')])
rep('ButtonBase.qml',[(': parent.text',': tl(parent.text)'),('highlight_hotkey(parent.text, ','highlight_hotkey(tl(parent.text), ')])
rep('DropdownBar.qml',[('text: parent.highlighted ? highlight(parent.text) : parent.text','text: parent.highlighted ? highlight(tl(parent.text)) : tl(parent.text)')])
rep('TreeIconButton.qml',[('string name: entry.full_name ? entry.full_name : entry.name','string name: tl(entry.full_name ? entry.full_name : entry.name)'),('text: parent.parent_name','text: tl(parent.parent_name)')])
rep('CustomHeroIconButton.qml',[('? civilization.name : ""','? tl(civilization.name) : ""'),('(": " + faction.name)','(": " + tl(faction.name))')])
rep('LegacyQuestIconButton.qml',[('tooltip: model.modelData.name + " (" + model.modelData.civilization.name + ")"','tooltip: tl(model.modelData.name) + " (" + tl(model.modelData.civilization.name) + ")"')])
rep('LoadingScreen.qml',[('text: random_element(wyrmgus.defines.tips)','text: tl(random_element(wyrmgus.defines.tips))'),('text: wyrmgus.loading_message','text: tl(wyrmgus.loading_message)'),('loading_tip.text = random_element(wyrmgus.defines.tips)','loading_tip.text = tl(random_element(wyrmgus.defines.tips))')])
rep('TopBar.qml',[('wyrmgus.this_player.age.name','tl(wyrmgus.this_player.age.name)'),('format_text("Food" + "\\n"','format_text(tl("Food") + "\\n"')])
rep('menus/MenuBase.qml',[('highlight(parent.title)','highlight(tl(parent.title))')])
rep('dialogs/DialogBase.qml',[('		text: dialog.title','		text: tl(dialog.title)')])
rep('dialogs/PopulationDialog.qml',[('				text: modelData.type.name','				text: tl(modelData.type.name)'),('text: modelData.employment_type ? modelData.employment_type.name : "Unemployed"','text: tl(modelData.employment_type ? modelData.employment_type.name : "Unemployed")')])
rep('dialogs/DiplomacyDialog.qml',[('				text: modelData.name','				text: tl(modelData.name)')])
rep('dialogs/JoinGameConnectingDialog.qml',[('text: "Connecting to " + server_address + "..."','text: tl("Connecting to " + server_address + "...")')])
rep('dialogs/CreateCustomHeroDialog.qml',[('return entry.name + ": " + entry.get_upgrade_effects_qstring()','return tl(entry.name) + ": " + tl(entry.get_upgrade_effects_qstring())')])
for f in ('menus/MultiplayerGameHostMenu.qml','menus/MultiplayerGameJoinMenu.qml'):
    rep(f,[('text: player_ready ? "Ready" : "Preparing"','text: tl(player_ready ? "Ready" : "Preparing")')])
for f in ('menus/LoadMapMenu.qml','menus/CreateMultiplayerGameMenu.qml'):
    rep(f,[('("Name: " + ','(tl("Name:") + " " + '),('("File: " + ','(tl("File:") + " " + '),('("Players: " + ','(tl("Players:") + " " + '),('("Size: " + ','(tl("Size:") + " " + ')])
rep('menus/LegacyQuestsMenu.qml',[('text: get_completed_quests_count() + "/" + entries.length + " Quests Completed"','text: tl(get_completed_quests_count() + "/" + entries.length + " Quests Completed")')])
rep('menus/ResultsMenu.qml',[('text: wyrmgus.game.results.victory ? "Victory" : (wyrmgus.game.results.defeat ? "Defeat" : "Draw")','text: tl(wyrmgus.game.results.victory ? "Victory" : (wyrmgus.game.results.defeat ? "Defeat" : "Draw"))'),('text: modelData.name + " ("','text: tl(modelData.name) + " ("')])
rep('menus/CampaignMenu.qml',[('campaign.timeline.name)','tl(campaign.timeline.name))'),('wyrmgus.get_difficulty_name(campaign.quest.highest_completed_difficulty_index)','tl(wyrmgus.get_difficulty_name(campaign.quest.highest_completed_difficulty_index))')])
with open(OUT+'wiersze.tsv','w',encoding='utf8') as o:
    n=0
    esc=lambda s:s.replace('\\','\\\\').replace('\t','\\t').replace('\r','')
    for f in sorted(E):
        for i,a,b in sorted(E[f]):
            # w "new" używamy literalnego \n jako końca wiersza tylko przez znacznik
            parts=b.split('\\n') if ('objective_string' in b or 'pl = "Polski"' in b or 'import "pl.js"' in b or 'Pl.tl(text)' in b) else [b]
            o.write(f'{f}\t{i}\t{esc(a)}\t'+'\\n'.join(esc(p) for p in parts)+'\n'); n+=1
print('wiersze',n)
