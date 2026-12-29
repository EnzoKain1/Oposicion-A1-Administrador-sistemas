"""Exámenes oficiales de C1, C2 y A1 -> oficiales.json + img/"""
import json,re,sys,math,subprocess,os,glob
from collections import Counter,defaultdict
sys.path.insert(0,'of')
import unicodedata
norm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
nk=lambda s:re.sub(r'[\W_]+','',norm(s)) or s
E='/home/claude/ext/'
A=json.load(open('ampliacion.json'));OPT=A['op']
Q={};KEY={};CX=[];CXI={};EX=[]
LO={'I':1,'II':10,'III':16,'IV':25}
clean=lambda s:re.sub(r'[ \t]+',' ',s.replace('\xa0',' ')).strip()
def addq(op,q,o,c,tp,src,cx=None,**k):
    q=clean(q);o=[clean(x) for x in o]
    key=(op,cx,nk(q)[:400],tuple(sorted(nk(x) for x in o)),nk(o[c]))
    if key in KEY:
        r=Q[KEY[key]]
        if src not in r['src']: r['src'].append(src)
        return r['id']
    i='o-%s-%d'%(op,len(Q)+1);r={'id':i,'op':op,'q':q,'o':o,'a':c,'of':1,'src':[src]}
    if tp: r['tp']=tp
    if cx is not None: r['cx']=cx
    r.update(k);Q[i]=r;KEY[key]=i;return i
def addcx(n,x):
    k=json.dumps(x,ensure_ascii=False)
    if k not in CXI: CXI[k]=len(CX);CX.append({'n':n,'x':x})
    return CXI[k]
os.makedirs('site/img',exist_ok=True)
def img(path,alt):
    n=re.sub(r'[^a-z0-9]+','-',os.path.basename(path)[:-4].lower())+'.webp'
    if not os.path.exists('site/img/'+n):
        from PIL import Image
        im=Image.open(path).convert('RGB')
        if im.width>1100: im=im.resize((1100,round(im.height*1100/im.width)))
        im.save('site/img/'+n,quality=82,method=6)
    from PIL import Image
    w,h=Image.open('site/img/'+n).size
    return {'i':'img/'+n,'a':alt,'w':w,'h':h}
def part(n,ids,res,c):
    """El hueco de las anuladas lo ocupan las reservas, por orden"""
    falta=max(0,c-len(ids));return {'n':n,'q':ids+res[:falta],'r':res[falta:],'x':falta}
# ---- C1
C=json.load(open(E+'simulador-tai/examenes_json/catalogo_oficiales.json'))
sup=defaultdict(list)
for s in C['supuestos']: sup[re.sub(r'-(III|IV)$','',s['id'])[3:]].append(s)
TN={'TAI_LI_2025_modeloA':('Libre 2025','23 de mayo de 2026',2025,80,20),'TAI_LI_2025_extraordinario':('Libre 2025, extraordinario','',2025,80,20),'TAI_LI_2024_modeloA':('Libre 2024','14 de diciembre de 2024',2024,80,20),'TAI_LI_2023_modeloUnico':('Libre 2022','celebrado en 2023',2022,80,20),'TAI_LI_2019_modeloUnico':('Libre 2019','',2019,80,20),'TAI_LI_2018_OEP2018':('Libre 2018','dos ejercicios separados',2018,100,30),
 'TAI_PI_2025_modeloA':('Promoción interna 2025','',2025,50,12),'TAI_PI_2024_modeloA':('Promoción interna 2024','',2024,50,12),'TAI_PI_2022_OEP2020_2022':('Promoción interna 2022','',2022,50,12),'TAI_PI_2019_OEP2019':('Promoción interna 2019','',2019,50,12),'TAI_PI_2018_OEP2018':('Promoción interna 2018','',2018,50,12)}
for e in C['examenes']:
    n,f,y,c1,c2=TN[e['id']];src='TAI '+n[0].lower()+n[1:]
    A1,R1=[],[]
    for q in e['preguntas']: (R1 if q.get('reserva') else A1).append(addq('c1',q['q'],q['o'],q['c'],LO[q['b']]+q['t']-1,src,y=y))
    P=[part('Primera parte',A1,R1,c1)];S=[]
    for s in sorted(sup[e['id']],key=lambda s:s['b']):
        x=[]
        for p in re.split(r'\n+',s['contexto']): 
            p=clean(p)
            if p: x.append({'p':p})
        for im in s.get('img',[]): x.append(img(E+'simulador-tai/'+im['src'],im['alt']))
        r='I' if s['b']=='III' else 'II';cx=addcx(f'Supuesto {r}, {src}',x)
        a,b=[],[]
        for q in s['preguntas']: (b if q.get('reserva') else a).append(addq('c1',q['q'].replace("''",'"') if 'type=' in q['o'][0] else q['q'],[z.replace("''",'"') if 'type=' in z else z for z in q['o']],q['c'],None,src,cx=cx,y=y))
        S.append(part(f'Supuesto {r}: '+('desarrollo' if r=='I' else 'sistemas y comunicaciones'),a,b,c2))
    EX.append({'op':'c1','n':n,'f':f,'y':y,'p':P,'s':S,**({'pi':1} if '_PI_' in e['id'] else {})})
# ---- C2
CN={'2026-L':('Libre 2025','23 de mayo de 2026'),'2025-LX':('Libre 2024, extraordinario','7 de febrero de 2025'),'2024-L':('Libre 2024','14 de diciembre de 2024'),'2023-L':('Libre 2022','celebrado en 2023'),'2023-E':('Estabilización 2022','celebrado en 2023'),'2022-L':('Libre 2019','celebrado en 2022'),'2022-LX':('Libre 2019, extraordinario','celebrado en 2022'),'2022-E':('Estabilización','celebrado en 2022'),'2022-EX':('Estabilización, extraordinario','celebrado en 2022'),'2019-L':('Libre 2018','celebrado en 2019'),'2017-L':('Libre 2017','plantilla provisional')}
TM={q['id']:q for q in json.load(open(E+'oposita/public/datos/preguntas.json'))}
NOTA={'2025-LX-P2-002':'Respuesta de la plantilla definitiva. Es discutible: el art. 13.1 del RD 366/2007 pide evitar siglas y abreviaturas en la atención a personas con discapacidad.','2025-LX-P2-030':'Respuesta de la plantilla definitiva. Es discutible: en Outlook esa agrupación de destinatarios se llama «grupo de contactos».','2025-LX-P2-029':'Respuesta de la plantilla definitiva. Es discutible: la firma y la etiqueta no son obligatorias para enviar un correo.'}
for k,(n,f) in CN.items():
    D=json.load(open(E+f'oposita/scripts/datos/oficiales/{k}.json'));src='Auxiliar '+n[0].lower()+n[1:];y=int(k[:4])
    pp={1:([],[]),2:([],[])};tot=Counter()
    imgs={re.sub(r'^.*-tabla-','',os.path.basename(p))[:-4]:p for p in glob.glob(E+f'oposita/public/datos/imagenes/{k}-tabla-*.png')}
    for q in D:
        x=q['examen'];tot[x['parte']]+=not x['reserva']
        if q['estado']=='anulada' or not q['correcta']: continue
        cx=None
        if q['tabla'] or q['contexto']:
            t=[{'p':clean(q['contexto'])}] if q['contexto'] else []
            if q['tabla']:
                a=norm(q['tabla']);assert a in imgs,(k,a,imgs.keys());t.append(img(imgs[a],'Tabla de datos «%s» del examen'%q['tabla']))
            cx=addcx(('Tabla: '+q['tabla']) if q['tabla'] else 'Enunciado común',t)
        tp=TM[q['id']]['tema'] if q['id'] in TM else None
        i=addq('c2',q['enunciado'],[q['opciones'][z] for z in 'abcd'],'abcd'.index(q['correcta']),tp,src,cx=cx,y=y,**({'e':NOTA[q['id']]} if q['id'] in NOTA else {}),**({'old':2} if q['id'] in('2026-L-P2-006','2017-L-P2-016') else {}),**({'nb':1} if q['no_barajar_opciones'] else {}))
        pp[x['parte']][x['reserva']].append(i)
    EX.append({'op':'c2','n':n,'f':f,'y':y,'p':[part('Primera parte: organización pública y psicotécnicos',*pp[1],tot[1]),part('Segunda parte: '+('actividad administrativa y ofimática' if y>2019 else 'ofimática'),*pp[2],tot[2])],'s':[]})
# ---- A1
import io,contextlib
import a1 as PA
st={}
for q in json.load(open(E+'oposiciones-telegram-bot/data/quiz_correct.json')).values(): st[nk(q['title'])[:200]]=q['status']
AN=[('a1_age_2022_ordinario','2022',2022),('a1_age_2022_extraordinario','2022, extraordinario',2022),('a1_age_2020','2020',2020),('a1_age_2020_extraordinario','2020, extraordinario',2020),('a1_age_2019','2019',2019),('a1_age_2019_(extraordinario)','2019, extraordinario',2019),('a1_age_2018','2018',2018),('a1_age_2018_(extraordinario)','2018, extraordinario',2018),('a1_age_2017','2017',2017),('a1_age_2016','2016',2016),('a1_age_2015','2015',2015),('a1_age_2014','2014',2014),('a1_age_2013','2013',2013)]
LOW=re.compile(r'(^|\D)(15/1999|1720/2007|11/2007|59/2003|1671/2009|6/1997|30/1992|3/2010|3/2011|30/2007)\b')
baj=0
for f,n,y in AN:
    qs,_=PA.parse(f);ids=[]
    for q in qs:
        if len({nk(x) for x in q['o']})!=4 and len(set(q['o']))!=4: baj+=1;print('descartada',f,q['n'],q['o']);continue
        s=st.get(nk(q['q'])[:200])
        if s=='ERRÓNEA': baj+=1;continue
        ids.append(addq('a1',q['q'],q['o'],q['c'],q['t'],'A1 TIC '+n,y=y,**({'old':1} if s=='DEROGADA' else {'old':2} if s=='DESFASADA' else {})))
    EX.append({'op':'a1','n':n,'f':'','y':y,'p':[{'n':'Primer ejercicio','q':ids,'r':[],'x':0}],'s':[]})
print('A1 fuera',baj)
for q in Q.values():
    if LOW.search(q['q']): q.setdefault('old',1)
    if any(re.search(r'\b[abcd]\) (y|o) |respuestas? [abcd]\b|\b[ABCD]\) y |[Oo]pciones? [abcdABCD]\b|anteriores|[Aa]mbas|^[abcd] y [abcd]\b|^La [abcd] y|afirmaciones son|respuestas son',x) for x in q['o']): q['nb']=1
# ---- C1 y C2 revisadas a mano: (texto de control, 1 norma derogada / 2 desfasada / 0 vale con matiz, nota)
IVP='El IV Plan de Gobierno Abierto (2020-2024) ya terminó: desde octubre de 2025 se aplica el V Plan (2025-2029).'
REV={'o-c1-840':('209/2003',1,'Ese artículo 17 lo añadió el RD 209/2003 al RD 772/1999, y se derogó en 2009. La respuesta se mantiene: hoy, según el art. 31.2 de la Ley 39/2015, el registro electrónico admite documentos todos los días del año durante las veinticuatro horas.'),
'o-c1-949':('1553/2005',1,'El RD 255/2025 derogó el RD 1553/2005. El DNI se rige ahora por ese nuevo real decreto.'),
'o-c1-281':('documento nacional de identidad',2,'La respuesta era la de la norma anterior. Con el RD 255/2025 (art. 11.3), los certificados del DNI duran dos años.'),
'o-c1-543':('España Digital 2025',2,'España Digital 2025 se actualizó en 2022 como España Digital 2026.'),
'o-c1-406':('IV Plan',2,IVP),'o-c2-1449':('Plan de Gobierno Abierto',2,IVP),'o-c2-1560':('Plan de Gobierno Abierto',2,IVP),'o-c2-1327':('IV Plan',2,IVP),
'o-c2-1990':('Gobierno Abierto',2,'El Tercero era el último en 2017. Después llegaron el IV Plan (2020-2024) y el V (2025-2029).'),
'o-c1-683':('Port@firmas',2,'La opción habla de una fecha, principios de 2020, que ya pasó.'),
'o-c1-872':('.NET',2,'Era la respuesta en 2024. La última versión con soporte a largo plazo es .NET 10, de noviembre de 2025.'),
'o-c1-430':('macOS',2,'Ventura era la más reciente cuando se hizo el examen. Después han salido versiones nuevas.'),
'o-c2-1515':('Android',2,'Android 14 era la última cuando se hizo el examen. Después han salido versiones nuevas.'),
'o-c1-1011':('Ley de Dependencia',2,'La Ley 4/2026 cambió la definición desde el 23 de octubre de 2026: habla de situación de dependencia, de cuidados y apoyos, y de actividades de la vida diaria, sin «básicas».'),
'o-c1-541':('39/2006',0,'La respuesta sigue valiendo, pero desde la Ley 4/2026 el art. 26 dice «actividades de la vida diaria», sin «básicas».'),
'o-c2-1467':('39/2006',0,'La respuesta sigue valiendo, pero desde la Ley 4/2026 el art. 26 dice «actividades de la vida diaria», sin «básicas».'),
'o-c2-2055':('HAP/7/2014',1,'La Orden PCM/1383/2021 derogó la Orden HAP/7/2014 en diciembre de 2021.'),
'o-c2-1745':('1720/2007',1,'La Ley Orgánica 15/1999 y su reglamento ya no rigen la protección de datos: hoy se aplican el RGPD y la Ley Orgánica 3/2018.')}
for i,(t,o,n) in REV.items():
    q=Q[i];assert t in q['q'] or any(t in x for x in q['o']),i
    q['e']=n;q.pop('old',None)
    if o: q['old']=o
# ---- explicación: el fragmento de nuestra teoría que responde
TX={};pl=lambda s:re.sub(r'[*`]','',s)
def frag(x):
    for s in x:
        for b in s['b']:
            if 'p' in b: yield s['h'],pl(b['p'])
            elif 'l' in b:
                for l in b['l']:
                    if isinstance(l,str): yield s['h'],pl(l)
                    else:
                        z=[v for v in l.values() if isinstance(v,str)]
                        if z: yield s['h'],pl(' '.join(z))
                        for v in l.values():
                            if isinstance(v,list):
                                for w in v:
                                    if isinstance(w,str): yield s['h'],pl(w)
def th(r):
    if r not in TX: TX[r]=list(frag(json.load(open('site/temario/'+r+'.json'))+A['sp'].get(r,{'x':[]})['x']))
    return TX[r]
SW=set('segun articulo ley real decreto cual siguientes respuesta correcta incorrecta señale senale indique conforme acuerdo siguiente relacion entre sobre como para por con del los las una uno que son esta este cuando debe puede ser sera mediante octubre diciembre noviembre'.split())
tk=lambda s:[w[:8] for w in re.findall(r'[a-z0-9][a-z0-9./_-]*[a-z0-9]|[a-z0-9]',norm(s)) if (len(w)>2 or w.isdigit()) and w not in SW]
NEG=re.compile(r'\b(NO|INCORRECT[AO]|FALS[AO]|EXCEPTO|SALVO|ERRÓNE[AO]|CONTRARI[AO])\b|(?i:\bfals[ao]\b|\bincorrect[ao]\b|\bno es\b|\bno se\b)')
IDX={}
def topicfr(op,t):
    if (op,t) not in IDX:
        T=OPT[op]['t'][t-1];F=[]
        for r in T['r']: F+=th(r)
        for u in T['u']: F+=list(frag(A['u'][u]['x']))
        S=[]
        for h,p in F:
            for s in re.split(r'(?<=[.;]) (?=[A-ZÁÉÍÓÚ¿«])',p) if len(p)>420 else [p]: S.append((h,s,Counter(tk(h+' '+s)),set(tk(s))))
        df=Counter(w for x in S for w in x[2]);IDX[op,t]=(S,df,sum(sum(x[2].values()) for x in S)/max(1,len(S)))
    return IDX[op,t]
ne=Counter()
for q in Q.values():
    if q.get('e') or not q.get('tp') : continue
    S,df,av=topicfr(q['op'],q['tp']);N=len(S)
    w=lambda t:math.log(1+(N-df[t]+.5)/(df[t]+.5))
    ok=set(tk(q['o'][q['a']]));bad=[set(tk(x)) for i,x in enumerate(q['o']) if i!=q['a']];com=set.intersection(*bad) if bad else set()
    neg=bool(NEG.search(q['q']));qt=set(tk(q['q']))
    key={t for t in ok if t not in com and t not in qt}
    if neg or not key: ne[q['op']+' sin']+=1;continue
    best=None
    for h,s,c,cs in S:
        L=.3+.7*sum(c.values())/av
        cov=sum(w(t) for t in key if t in cs)/sum(w(t) for t in key)
        if cov<.85: continue
        qc=sum(w(t) for t in qt if t in c)/max(.1,sum(w(t) for t in qt))
        ob=max((sum(w(t) for t in b-ok if t in c)/max(.1,sum(w(t) for t in b-ok)) if b-ok else 0) for b in bad)
        sc=cov+1.4*qc-.12*L-.3*(ob>.8)
        if qc>=.5 and ob<.9 and (best is None or sc>best[0]): best=(sc,h,s,cov,qc)
    if best and len(best[2])<=520 and len(best[2])>25:
        s=best[2];q['e']='En la teoría («%s»): %s'%(best[1],s if s[-1] in '.:;!?»)' else s+'.');ne[q['op']+' con']+=1
    else: ne[q['op']+' sin']+=1
for q in Q.values(): q['src']=q['src'][0]+(' y '+str(len(q['src'])-1)+' más' if len(q['src'])>1 else '')
print(ne,len(Q),Counter(q['op'] for q in Q.values()),'old',Counter((q['op'],q.get('old')) for q in Q.values()),'cx',len(CX))
for i,e in enumerate(EX): print(i,e['op'],e['n'],[(len(p['q']),len(p['r']),p['x']) for p in e['p']+e['s']])
json.dump({'q':list(Q.values()),'cx':CX,'ex':EX},open('oficiales.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(os.path.getsize('oficiales.json'),sum(os.path.getsize(f) for f in glob.glob('site/img/*')),len(os.listdir('site/img')))
