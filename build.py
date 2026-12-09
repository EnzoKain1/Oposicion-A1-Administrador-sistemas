import re
import json,collections
topics={1:"Constitución, Cortes Generales y Gobierno",2:"Transparencia, igualdad y no discriminación",3:"Procedimiento administrativo y régimen jurídico",4:"Protección de datos personales",5:"Identidad y firma electrónica",6:"ENS, ENI y seguridad en la Administración",7:"Reglamento europeo de Inteligencia Artificial",8:"Arquitectura de computadores y cloud",9:"Sistemas operativos",10:"Lenguajes y paradigmas de programación",11:"Bases de datos relacionales y SQL",12:"Inteligencia de negocio y almacenes de datos",13:"Contenedores y microservicios",14:"TCP/IP e Internet",15:"Seguridad de la información y criptografía",16:"Software libre y propiedad intelectual",17:"Gestión documental y archivo electrónico",18:"Fundamentos de Inteligencia Artificial",19:"Ciclo de vida y metodologías",20:"Planificación y gestión de proyectos",21:"Requisitos y modelado UML",22:"Diseño de BD, estructuras de datos y algoritmos",23:"Pruebas, calidad y DevOps",24:"Desarrollo web y plataformas",25:"Accesibilidad y usabilidad",26:"Big Data y NoSQL",27:"Administración de sistemas y servicios",28:"Almacenamiento, CPD y alta disponibilidad",29:"Redes locales e inalámbricas",30:"Redes WAN y enrutamiento",31:"Seguridad perimetral y VPN",32:"Correo, VoIP, movilidad e IoT"}
blk=lambda t:1 if t<=7 else 2 if t<=18 else 3 if t<=26 else 4
qs=[];seen=set()
for f in ["b1","b2","b3","b4"]:
  for n,l in enumerate(open(f"data/{f}.txt",encoding="utf8"),1):
    l=l.strip()
    if not l: continue
    p=l.split("|"); assert len(p)==8,(f,n,len(p),l)
    t=int(p[0]); assert t in topics
    a="ABCD".index(p[6])
    assert len(set(p[2:6]))==4,(f,n)
    key=p[1]; assert key not in seen,(f,n); seen.add(key)
    qs.append({"id":f"g{len(qs)+1}","t":t,"q":p[1],"o":p[2:6],"a":a,"e":p[7]})
for f in ["q1","q2","q3","q4","r1","r2","r3","r4","s1","s2","s3","s4","s5"]:
  t=None
  for n,l in enumerate(open(f"data/gen/{f}.txt",encoding="utf8"),1):
    l=l.strip()
    if not l: continue
    if l.startswith("# "): t=int(l[2:]); continue
    p=[x.strip() for x in l.split("||")]; assert len(p)==6,(f,n,len(p),l)
    assert len(set(p[1:5]))==4,(f,n,l)
    key=p[0]; assert key not in seen,(f,n,l); seen.add(key)
    qs.append({"id":f"g{len(qs)+1}","t":t,"q":p[0],"o":p[1:5],"a":0,"e":p[5]})
qs+=json.load(open("data/oficial.json",encoding="utf8"))
c=collections.Counter(q["t"] for q in qs); print(len(qs),dict(c))
print(collections.Counter(q["a"] for q in qs))
th={};cur=None
for l in open("data/theory.txt",encoding="utf8"):
  l=l.rstrip("\n")
  if l.startswith("## "): cur=int(l[3:]); th[cur]=[]
  elif l.startswith("### "): th[cur].append({"h":l[4:],"i":[]})
  elif l.startswith("- "): th[cur][-1]["i"].append(l[2:])
assert set(th)==set(topics),set(topics)-set(th)
print("theory items",sum(len(x["i"]) for v in th.values() for x in v))
tem=[]
for f in ["t1","t2","t3","t4"]:
  for l in open(f"data/{f}.txt",encoding="utf8"):
    l=l.rstrip("\n")
    if l.startswith("## "):
      code,t,title=[x.strip() for x in l[3:].split("|",2)];tem.append({"c":code,"t":int(t),"n":title,"s":[]})
    elif l.startswith("### "): tem[-1]["s"].append({"h":l[4:],"i":[]})
    elif l.startswith("  - ") and sec["b"] and "l" in sec["b"][-1]:
      flush();lst=sec["b"][-1]["l"];last=lst[-1]
      if isinstance(last,str): last=lst[-1]={"t":last,"s":[]}
      last["s"].append(l[4:])
    elif l.startswith("- "): tem[-1]["s"][-1]["i"].append(l[2:])
import collections
print("temas",len(tem),collections.Counter(x["c"].split(".")[0] for x in tem),"bullets",sum(len(y["i"]) for x in tem for y in x["s"]))
assert all(x["t"] in topics for x in tem)
import glob,re as _re
txt={}
files=sorted(glob.glob("data/x*.txt"))
full=sorted(glob.glob("data/full/*.txt"))
fullcodes=set()
for f in full:
  fullcodes.add(open(f,encoding="utf8").readline().strip()[3:].strip() if open(f,encoding="utf8").readline().startswith("## ") else None)
for f in files+full:
  code=None;sec=None;para=[]
  def flush():
    global para
    if para and sec is not None:
      sec["b"].append({"p":" ".join(para)})
    para=[]
  for l in open(f,encoding="utf8"):
    if re.match(r"\d+\. ",l): l="- "+l
    l=l.rstrip("\n")
    if l.startswith("## "):
      flush();code=l[3:].strip()
      if f in files and code in fullcodes: code="_skip"
      if not (f in full and code in txt): txt[code]=[]
      sec=txt[code][-1] if txt[code] else None
    elif l.startswith("#### "):
      flush();sec["b"].append({"h4":l[5:]})
    elif l.startswith("### "):
      flush();sec={"h":l[4:],"b":[]};txt[code].append(sec)
    elif l.startswith("  - ") and sec["b"] and "l" in sec["b"][-1]:
      flush();lst=sec["b"][-1]["l"];last=lst[-1]
      if isinstance(last,str): last=lst[-1]={"t":last,"s":[]}
      last["s"].append(l[4:])
    elif l.startswith("- "):
      flush()
      if sec["b"] and "l" in sec["b"][-1]: sec["b"][-1]["l"].append(l[2:])
      else: sec["b"].append({"l":[l[2:]]})
    elif not l.strip(): flush()
    else: para.append(l.strip())
  flush()
codes=[x["c"] for x in tem]
txt.pop("_skip",None);print("completos",sorted(c for c in fullcodes if c));print("texto temas",len(txt),"faltan",[c for c in codes if c not in txt],"sobran",[c for c in txt if c not in codes])
words=0
for x in tem:
  x["x"]=txt.get(x["c"],[])
  w=sum(len((b.get("p") or b.get("h4") or " ".join(i if isinstance(i,str) else i["t"]+" "+" ".join(i["s"]) for i in b.get("l",[]))).split()) for s_ in x["x"] for b in s_["b"]);x["w"]=w;words+=w
print("palabras",words,"min/max",min(x["w"] for x in tem),max(x["w"] for x in tem))
import os
os.makedirs("temario",exist_ok=True)
for x in tem:
  json.dump(x.pop("x"),open(f"temario/{x['c']}.json","w",encoding="utf8"),ensure_ascii=False,separators=(",",":"))
out={"temario":tem,"theory":th,"blocks":{"1":"Organización del Estado y Administración electrónica","2":"Tecnología básica","3":"Desarrollo de sistemas","4":"Sistemas y comunicaciones"},"topics":[{"id":k,"b":blk(k),"n":v} for k,v in topics.items()],"questions":qs}
json.dump(out,open("questions.json","w",encoding="utf8"),ensure_ascii=False,separators=(",",":"))
