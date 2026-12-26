import json,re,random
def fold(L):
    """Une las líneas entre ``` en una sola marca de código."""
    o=[];c=None
    for l in L:
        if l.strip().startswith('```'):
            if c is None: c=[]
            else: o.append('\x01'+'\x02'.join(c));c=None
        elif c is not None: c.append(l.rstrip())
        else: o.append(l)
    assert c is None,L[0];return o
def cod(l): return {'c':l[1:].replace('\x02','\n')}
d=json.load(open('questions.json'))
A2={t['c'] for t in d['temario']}
def parse(fs):
    U={};Q=[]
    for f in fs:
        for ch in re.split(r'^@@ ',open(f,encoding='utf8').read(),flags=re.M)[1:]:
            L=fold(ch.split('\n'));uid,n=[s.strip() for s in L[0].split('|',1)]
            assert uid not in U
            x=[];k=[];q=None;w=0
            for l in L[1:]:
                l=l.rstrip()
                if not l: continue
                if l.startswith('\x01'): x[-1]['b'].append(cod(l))
                elif l.startswith('# '): x.append({'h':l[2:],'b':[]})
                elif l.startswith('## '): x[-1]['b'].append({'h4':l[3:]})
                elif l.startswith('- '):
                    b=x[-1]['b']
                    if b and 'l' in b[-1]: b[-1]['l'].append(l[2:])
                    else: b.append({'l':[l[2:]]})
                elif l.startswith('> '): k.append(l[2:])
                elif l.startswith('? '): q={'q':l[2:],'o':[],'a':0,'e':'','u':uid}; Q.append(q)
                elif l.startswith('+ '): q['o'].insert(0,l[2:]); 
                elif l.startswith('~ '): q['o'].append(l[2:])
                elif l.startswith('= ') and q: q['e']=l[2:]
                else:
                    assert q is None,(uid,l); x[-1]['b'].append({'p':l})
                if q is None: w+=len(l.split())
            U[uid]={'n':n,'x':x,'k':k,'w':w}
    cnt={}
    for q in Q:
        assert len(q['o'])==4 and len(set(q['o']))==4 and q['e'],q
        cnt[q['u']]=cnt.get(q['u'],0)+1; q['id']=f"n-{q['u']}-{cnt[q['u']]}"
    return U,Q
def more(f):
    for ch in re.split(r'^@@ ',open(f,encoding='utf8').read(),flags=re.M)[1:]:
        L=fold(ch.split('\n'));u=U[L[0].strip()]
        for l in L[1:]:
            l=l.rstrip()
            if not l: continue
            x=u['x']
            if l.startswith('\x01'): x[-1]['b'].append(cod(l))
            elif l.startswith('# '): x.append({'h':l[2:],'b':[]})
            elif l.startswith('## '): x[-1]['b'].append({'h4':l[3:]})
            elif l.startswith('- '):
                bb=x[-1]['b']
                if bb and 'l' in bb[-1]: bb[-1]['l'].append(l[2:])
                else: bb.append({'l':[l[2:]]})
            elif l.startswith('> '): u['k'].append(l[2:])
            else: x[-1]['b'].append({'p':l})
            u['w']+=len(l.split())
U,Q=parse(['c1.txt','c2.txt','c3.txt','c4.txt','g1.txt'])
for f in ['d1.txt','d2.txt','d3.txt']: more(f)
P1={k:(len(u['x']),len(u['k'])) for k,u in U.items()}
for f in ['e1.txt','e2.txt','e3.txt','e4.txt','e5.txt','e6.txt','e7.txt','e8.txt']: more(f)
K12={k:(len(u['x']),len(u['k'])) for k,u in U.items()}
for f in ['f1.txt','f2.txt','f3.txt','f4.txt','f5.txt','f6.txt','f7.txt','f8.txt','f9.txt','f10.txt','f11.txt','f12.txt','f13.txt','f14.txt','f15.txt','f16.txt','f17.txt','f18.txt','f19.txt','f20.txt','f21.txt']: more(f)
for k,u in U.items():
    if len(u['x'])>P1[k][0]: u['p']=P1[k]
cur=None
for l in list(open('extra.txt',encoding='utf8'))+list(open('extra2.txt',encoding='utf8')):
    l=l.strip()
    if not l: continue
    if l.startswith('# '): cur=l[2:].lstrip('+'); assert cur in U or l[2]=='+',cur; continue
    p=[a.strip() for a in l.split(' || ')]
    assert len(p)==6 and len(set(p[1:5]))==4,l
    n=sum(q['u']==cur for q in Q)+1
    Q.append({'q':p[0],'o':p[1:5],'a':0,'e':p[5],'u':cur,'id':f'n-{cur}-{n}'})
import hashlib
T=[]
for ch in re.split(r'^## ',open('tablas.txt',encoding='utf8').read()+'\n'+open('tablas2.txt',encoding='utf8').read()+'\n'+open('tablas3.txt',encoding='utf8').read()+'\n'+open('tablas4.txt',encoding='utf8').read(),flags=re.M)[1:]:
    L=ch.strip().split('\n');u,qa,qb=[a.strip() for a in L[0].split(' | ')]; assert u in U or u[0]=='+',u; u=u.lstrip('+')
    R=[[a.strip() for a in l.split(' || ')] for l in L[1:]]
    assert len(R)>=4 and all(len(r)==2 for r in R) and len({r[0] for r in R})==len(R)==len({r[1] for r in R}),L[0]
    cap=lambda s:s[0].upper()+s[1:]
    for i,(a,bb) in enumerate(R):
        for w,(tpl,x,y,c) in enumerate(((qa,a,bb,1),(qb,bb,a,0))):
            if '%s' not in tpl: continue
            h=hashlib.md5((u+tpl+x).encode()).hexdigest()[:8]; rd=random.Random(h)
            bad=rd.sample([r[c] for j,r in enumerate(R) if j!=i],3)
            qq=tpl%x; qq=qq[0].upper()+qq[1:]
            T.append({'q':qq,'o':[cap(y)]+[cap(z) for z in bad],'a':0,'e':cap(a)+': '+bb+'.','u':u,'id':f'd-{u}-{h}'})
seen={q['q'] for q in Q}
for q in T:
    if q['q'] not in seen: seen.add(q['q']);Q.append(q)
    else: print('repetida',q['q'][:80])
assert len({q['id'] for q in Q})==len(Q)
print('tablas',len(T))
dup=[q['q'] for q in Q if sum(p['q']==q['q'] for p in Q)>1]; assert not dup,dup
BK=dict(a1='25tbg 36pert 37agil 38audi 40viab 41viab 42viab 45eni 46eni 47riesgo 52hpc 53virt 54disp 55nube 57virt 58soa 60unix 61winsrv 63sgbd 66net 67java 69libre 77marc 79crip 89arq 92arq 93patr 94proto 95metr 97ci 98metri 99estim 100mant 101mant 102mant 108red 110cab 111osi 113transp 114wifi 115snmp 116voip 118lan 123movil 125sred 130video 131iden 132virt 133colab',c1='1ce 2cor 3gob 5igu 9aee 12est 16mod 19patr 20net 24ci 25adm 28snmp 30movil 31osi 34cab 8eni 11video 21soa 22marc 26virt 27nube 29riesgo 32int',c2='1ce 2tcr 3cor 5gob 6gobab 7tbg 16igu 20aee')
BK={(o,int(re.match(r'\d+',x)[0])):re.sub(r'^\d+','',x) for o,v in BK.items() for x in v.split()}
exec(open('mapa.py',encoding='utf8').read())
QU={'Gobierno abierto y Agenda 2030':'gobab','Trabajo colaborativo, redes sociales y guía de comunicación digital':'colab','Auditoría informática':'audi'}
def mk(rows,o):
    out=[]
    for i,r in enumerate(rows,1):
        n,refs,us,ts,rx=(list(r)+['']*5)[:5]
        refs=refs.split() if refs else [];us=us.split() if us else [];ts=[int(t) for t in str(ts).split()] if ts else []
        assert all(a in A2 for a in refs),r; assert all(u in U for u in us),r; assert refs or us,r
        out.append({'n':n,'r':refs,'u':us,'t':ts,**({'qu':BK[o,i]} if (o,i) in BK else {}),**({'k':rx} if rx else {})})
    return out
op={'a1':{'g':A1G,'t':mk(A1,'a1')},'c1':{'g':C1G,'t':mk(C1,'c1')},'c2':{'g':C2G,'t':mk(C2,'c2')}}
SUP=[]
for ch in re.split(r'^@@ ',open('sup.txt',encoding='utf8').read(),flags=re.M)[1:]:
    L=ch.strip().split('\n');b,n=[a.strip() for a in L[0].split('|')];x=[];qs=[]
    for l in L[1:]:
        if l.startswith('? '):
            p=[a.strip() for a in l[2:].split(' || ')];assert len(p)==6 and len(set(p[1:5]))==4,l
            qs.append({'q':p[0],'o':p[1:5],'a':0,'e':p[5],'id':f's-{len(SUP)}-{len(qs)}'})
        elif l.startswith('- '):
            if x and 'l' in x[-1]: x[-1]['l'].append(l[2:])
            else: x.append({'l':[l[2:]]})
        else: x.append({'p':l})
    assert len(qs)==20,(n,len(qs));SUP.append({'b':b,'n':n,'x':x,'q':qs})
for o in op.values():
    assert o['g'][-1][1]==len(o['t']),(o['g'],len(o['t']))
assert {q['u'] for q in Q if q['u'] not in U}<=set(BK.values()),{q['u'] for q in Q if q['u'] not in U}-set(BK.values())
used={u for o in op.values() for t in o['t'] for u in t['u']}
assert used==set(U),set(U)-used
import unicodedata
norm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
for k,o in op.items():
    for i,t in enumerate(o['t'],1):
        rel=[q for q in d['questions'] if q['t'] in t['t']]
        if t.get('k'):
            r=re.compile(t['k']); rel=[q for q in rel if r.search(norm(q['q']+' '+' '.join(q['o'])))]
        own=sum(q['u'] in t['u'] or q['u']==t.get('qu') for q in Q); t['c']=own+len(rel)
        if own+len(rel)<7: print('pocas',k,i,t['n'],own,len(rel))
import os
if os.path.exists('dur.json'):
    for k,m in json.load(open('dur.json')).items():
        U[k]['m'],U[k]['v']=m[:2]
        if len(m)>2: U[k]['m2'],U[k]['v2']=m[2:]
# --- suplemento de temas comunes y reparto de preguntas por tema del A2 ---
SP={}
for ch in re.split(r'^@@ ',open('s1.txt',encoding='utf8').read(),flags=re.M)[1:]:
    L=ch.split('\n');c=L[0].strip();assert c in A2 and c not in SP,c
    U['_sp']={'x':[],'k':[],'w':0};open('/tmp/_sp.txt','w',encoding='utf8').write('@@ _sp\n'+'\n'.join(L[1:]));more('/tmp/_sp.txt');s=U.pop('_sp');SP[c]={'x':s['x'],'w':s['w']}
def _walk(o):
    if isinstance(o,str): yield o
    elif isinstance(o,list):
        for a in o: yield from _walk(a)
    elif isinstance(o,dict):
        for a in o.values(): yield from _walk(a)
import math
from collections import Counter,defaultdict
_tk=lambda s:[w[:7] for w in re.findall(r'[a-z0-9]{3,}',norm(s))]
# Vocabulario y huecos (voc.txt): cada bloque va a una o varias unidades o temas
for ch in re.split(r'^@@ ',open('voc.txt',encoding='utf8').read(),flags=re.M)[1:]:
    L=ch.split('\n')
    for c in L[0].split():
        U['_v']={'x':[],'k':[],'w':0};open('/tmp/_v.txt','w',encoding='utf8').write('@@ _v\n'+'\n'.join(L[1:]));more('/tmp/_v.txt');v=U.pop('_v')
        if c in U: t=U[c]
        else: assert c in A2,c; t=SP.setdefault(c,{'x':[],'w':0})
        for h in v['x']: assert h['h'] not in {z['h'] for z in t['x']},(c,h['h'])
        t['x']+=v['x'];t['w']+=v['w']
_doc={t['c']:Counter(_tk(' '.join(_walk(json.load(open('site/temario/'+t['c']+'.json',encoding='utf8'))))+' '+' '.join(_walk(SP.get(t['c'],{}))))) for t in d['temario']}
_df=Counter(w for v in _doc.values() for w in v);_len={c:sum(v.values()) for c,v in _doc.items()};_av=sum(_len.values())/len(_len)
_by=defaultdict(list)
for t in d['temario']: _by[t['t']].append(t['c'])
HM={}
for q in d['questions']:
    cs=_by.get(22 if q['id']=='xmx7vjqthszyn68' else q['t'],[])
    if q['t']==7: HM[q['id']]='I.7'
    if len(cs)<2: continue
    ws=Counter(_tk(q['q']+' '+q['o'][q['a']]*1+' '+' '.join(q['o'])+' '+q.get('e','')))
    def sc(c): return sum(math.log(1+(len(_doc)-_df[w]+.5)/(_df[w]+.5))*_doc[c][w]*2.2/(_doc[c][w]+1.2*(.25+.75*_len[c]/_av)) for w in ws)
    HM[q['id']]=max(cs,key=sc)
SE=[]
for ch in re.split(r'^@@ ',open('se.txt',encoding='utf8').read(),flags=re.M)[1:]:
    L=fold(ch.split('\n'));o,n=[s.strip() for s in L[0].split('|',1)];e={'op':o,'n':n,'x':[],'q':[]};cur=e['x']
    for l in L[1:]:
        l=l.rstrip()
        if not l: continue
        if l.startswith('?? '): cur=[];e['q'].append({'q':l[3:],'r':cur})
        elif l.startswith('\x01'): cur.append(cod(l))
        elif l.startswith('- '):
            if cur and 'l' in cur[-1]: cur[-1]['l'].append(l[2:])
            else: cur.append({'l':[l[2:]]})
        else: cur.append({'p':l})
    assert len(e['q'])==5,(n,len(e['q']));SE.append(e)
json.dump({'u':U,'q':Q,'op':op,'sup':SUP,'sp':SP,'hm':HM,'se':SE,'nx':json.load(open('nx.json'))},open('ampliacion.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(U),len(Q),sum(u['w'] for u in U.values()),min(u['w'] for u in U.values()),max(u['w'] for u in U.values()))
print({k:(sum(1 for t in o['t'] if t['u']),sorted(t['c'] for t in o['t'])[:8]) for k,o in op.items()})
