import re,subprocess,json,os
P='/home/claude/ext/preparatic/pdf/'
def txt(f,*a): return subprocess.run(['pdftotext',*a,P+f,'-'],capture_output=True,text=True).stdout
def parse(name):
    t=txt(name+'.pdf','-layout')
    L=[l for l in t.replace('\f','\n').split('\n') if not re.search(r'hash: [0-9a-f]{20}',l) and not re.search(r'^\s*Actualizado el',l)]
    qs=[];cur=None;exp=1
    for l in L:
        s=l.strip()
        if not s: continue
        m=re.match(r'(\d+)\. (.*)',s)
        if m and int(m[1])==exp and not l.startswith('   '):
            cur={'n':exp,'q':[m[2]],'o':[]};qs.append(cur);exp+=1;continue
        if cur is None: continue
        m=re.match(r'([a-d])\) ?(.*)',s)
        if m and l.startswith('   ') and 'abcd'.index(m[1])==len(cur['o']): cur['o'].append([m[2]]);continue
        (cur['o'][-1] if cur['o'] else cur['q']).append(s)
    k={int(a):(b,int(c)) for a,b,c in re.findall(r'(\d+)\. ([a-d]) \(t\.(\d+)\)',txt('sol_'+name+'.pdf','-layout'))}
    out=[]
    for q in qs:
        if q['n'] not in k: print(name,'sin clave',q['n']);continue
        out.append({'q':' '.join(q['q']),'o':[' '.join(o) for o in q['o']],'c':'abcd'.index(k[q['n']][0]),'t':k[q['n']][1],'n':q['n']})
    return out,len(k)
if __name__=='__main__':
    N=['a1_age_2013','a1_age_2014','a1_age_2015','a1_age_2016','a1_age_2017','a1_age_2018','a1_age_2018_(extraordinario)','a1_age_2019','a1_age_2019_(extraordinario)','a1_age_2020','a1_age_2020_extraordinario','a1_age_2022_ordinario','a1_age_2022_extraordinario']
    R={}
    for n in N:
        o,k=parse(n);R[n]=o;print(n,len(o),k,'mal',[q['n'] for q in o if len(q['o'])!=4 or any(not x.strip() for x in q['o'])],'dupop',[q['n'] for q in o if len(set(q['o']))!=4])
    json.dump(R,open('/home/claude/work/of/a1.json','w'),ensure_ascii=False)
    A=json.load(open('/home/claude/work/pub/ampliacion.json'))['op']['a1']['t']
    import collections
    T=collections.defaultdict(list)
    for o in R.values():
        for q in o: T[q['t']].append(q['q'])
    for t in range(1,134,4): print(t,'MIO:',A[t-1]['n'][:55],'| PREP:',[x[:70] for x in T[t][:2]])
