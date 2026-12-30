import os,re,sys
T,GG=sys.argv[1],sys.argv[2]
bad=0;n=0
S=re.compile(r'"(?:[^"\\]|\\.)*"',re.S)
for d in('data','scripts','maps'):
    for r,_,fs in os.walk(T+d):
        for f in fs:
            p=os.path.join(r,f);o=p.replace(T,GG)
            a,b=open(o,'rb').read(),open(p,'rb').read()
            if a==b: continue
            n+=1; a=a.decode('latin1').replace('\r','');b=b.decode('latin1').replace('\r','')
            b=re.sub(r'\n\t*objective_string = "[^"\n]*"(?=\n)','',b); b=b.replace('\n\tpl = "Polski"','')
            if S.sub('""',a)!=S.sub('""',b):
                a0=re.sub(r'\n\t*objective_string = "[^"\n]*"(?=\n)','',a)
                if S.sub('""',a0)!=S.sub('""',b): bad+=1;print('STRUKTURA',p)
print('zmienione',n,'naruszona struktura',bad)
