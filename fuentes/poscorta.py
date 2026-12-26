# Tras build2.py: acorta la respuesta correcta que destacaba por larga y lleva el texto completo a la explicación
import json,re
from corta import obv
A=json.load(open('ampliacion.json',encoding='utf8'));M=json.load(open('corta4.json',encoding='utf8'));n=0;mal=[]
norm=lambda s:re.sub(r'\W+',' ',s.lower()).strip()
for q in A['q']:
    s=M.get(q['q'])
    if s and len(q['o'])==4 and q['o'][q['a']]!=s:
        old=q['o'][q['a']];q['o'][q['a']]=s;n+=1
        if len({norm(x) for x in q['o']})<4 or obv(q['o'],q['a']): mal.append((q['id'],s))
        if norm(old) not in norm(q.get('e','')): q['e']=f"Respuesta completa: {old.rstrip('.')}. {q.get('e','')}".strip()
print('acortadas',n,'quedan',[q['id'] for q in A['q'] if len(q['o'])==4 and obv(q['o'],q['a'])],mal)
raw=open('ampliacion.json',encoding='utf8').read(200);sep=(',',':') if '", "' not in raw and '": ' not in raw else None
json.dump(A,open('ampliacion.json','w',encoding='utf8'),ensure_ascii=False,separators=sep)
