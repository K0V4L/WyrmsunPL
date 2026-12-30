import sys,os,re,glob
os.environ['QT_QPA_PLATFORM']='offscreen'
from PyQt5.QtCore import *
from PyQt5.QtGui import QGuiApplication
from PyQt5.QtQml import *
# taka sama logika wczytywania .po jak w silniku
E={}
def load(p):
    st=None;cur=b'';mid=b''
    for l in open(p,'rb'):
        assert len(l)<4095
        if l[:1]==b'#': continue
        s=l
        if l.startswith(b'msgid '):
            if st=='S' and mid: E[mid]=cur
            st='I';cur=b'';s=l[6:]
        elif l.startswith(b'msgstr '):
            if st=='I': mid=cur
            st='S';cur=b'';s=l[7:]
        if s[:1]==b'"':
            i=1
            while i<len(s) and s[i:i+1]!=b'"':
                if s[i:i+1]==b'\\':
                    i+=1;c=s[i:i+1];cur+={b'n':b'\n',b't':b'\t',b'r':b'\r',b'"':b'"',b'\\':b'\\'}[c]
                else: cur+=s[i:i+1]
                i+=1
        assert len(cur)<16000
    E[mid]=cur
load('/tmp/w/t/translations/wyr-pl.po'); print('wpisy',len(E))
class T(QTranslator):
    def isEmpty(self): return False
    def translate(self,c,s,d=None,n=-1):
        b=s.encode() if isinstance(s,str) else bytes(s)
        return E.get(b,b).decode()
app=QGuiApplication([]); t=T(); app.installTranslator(t)
e=QQmlEngine(); comp=QQmlComponent(e)
comp.setData(b'import QtQml 2.12\nimport "pl.js" as Pl\nQtObject{ function tl(x){return Pl.tl(x)} }',QUrl.fromLocalFile('/tmp/w/t/interface/x.qml'))
o=comp.create(); print(comp.errorString())
def tl(x): return QMetaObject.invokeMethod(o,'tl',Qt.DirectConnection,Q_RETURN_ARG('QVariant'),Q_ARG('QVariant',x))
S='''You have completed the The Wyrm quest!

Rewards:
- Gain 500 ~<Copper~>
- One of these will occur:
	50% chance of:
	- Receive a ~<Militia~> unit at Lyr
	50% chance of:
	No effect
###Dwarven (Norlund Clan)
###Name: <a href='word:x'>Militia</a>

Civilization: <a href='civilization:dwarf'>Dwarven</a>

Class: Infantry

Costs: 600 Copper, 100 Lumber

Stats: 50 Hit Points, 3 Armor, 6 Damage, 1 Range, 4 Sight

Conditions:
	One of:
		<a href='x'>Writing</a> upgrade
		~<Lumber Mill~> class building
###Effects: +1 Damage for Archers, +20% Backstab Bonus for Thieves, +10% Copper Processing
###Stored: 1,500<br>Income: 20<br>Copper Processing Bonus: +10%
###Coal<br><span style='font-size: 10px;'><br>Stored: 5<br>Conversion Rate: 100%</span>
###Start Year: 1200 AD
###Build 4 Farms
###Train a Militia
###Highest Completed Difficulty: Hard
###Habsburg Dynastic Tree
###Delete Rugnur
###You have failed the The Wyrm quest. A hero necessary for the quest has died.
###Rank: Major
###- find idle worker
###Default Color: Blue

Effects: +5% Research Speed
###None
###Ukończ scenariusz „Dom na polach piasku”.
###Now hear me, all ye who dwell
In the lands beyond the sea,
Have 
###Encyclopedia: Jednostki
###Level: 3
###3 Opponents
###Durin must survive
###Acquired Abilities: Critical Strike (x2), Stun
###Type: Mercenary Company
###Deities: Odin, Thor'''
for s in S.split('###'): print(repr(s[:40]),'\n  =>',tl(s))
# składnia wszystkich plików QML
bad=0
for p in []:
    c=QQmlComponent(e,QUrl.fromLocalFile(p))
    for er in c.errors():
        m=er.toString()
        if 'is not installed' in m or 'unavailable' in m or 'is not a type' in m: continue
        bad+=1; print('QML',m)
print('błędy QML',bad)
