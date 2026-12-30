const KEY='gsi-a2-v1',SIM='opo-simulacro';
let DB={blocks:{},topics:[],questions:[]},NX={u:{},q:[],op:{}};
let st={err:{},stat:{},imp:[],rd:{},last:{},sp:{}};
try{const s=JSON.parse(localStorage.getItem(KEY)||'null');if(s)st=Object.assign(st,s)}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}};
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const shuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const plain=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const app=$('app'),SUPN={'II y III':'bloques II y III, desarrollo','II y IV':'bloques II y IV, sistemas'},ROM=['I','II','III','IV'];

// Oposiciones: formato del primer ejercicio según la última convocatoria publicada
const OPS={
 a1:{t:'Cuerpo Superior TIC del Estado',s:'133 temas. Última convocatoria: BOE de 18/12/2025',ex:{min:120,parts:[{n:'Temas específicos',g:[4,5,6,7],c:100},{n:'Temas generales',g:[0,1,2,3],c:30}]},
  info:'Primer ejercicio: hasta 130 preguntas en 120 minutos, 100 de temas específicos y 30 de generales. Cada error resta un tercio de acierto. Después hay un supuesto práctico escrito, que en 2025 duró 4 horas, y una prueba de inglés B2.'},
 a2:{t:'Gestión de Sistemas e Informática',s:'58 temas. Convocatoria: BOE de 26/11/2026',ex:{min:100,parts:[{n:'Programa completo',c:100}]},
  info:'Primer ejercicio: hasta 100 preguntas en 100 minutos. Cada error resta un tercio de acierto. El segundo es un supuesto práctico: 5 preguntas por escrito en 180 minutos.'},
 c1:{t:'Técnicos Auxiliares de Informática',s:'34 temas. Convocatoria: BOE de 26/11/2026',ex:{min:120,parts:[{n:'Primera parte: todo el programa',g:[0,1,2,3],c:80},{n:'Segunda parte: supuesto práctico',sup:1,c:20}]},
  info:'Ejercicio único de 120 minutos. Primera parte: hasta 80 preguntas de todo el programa. Segunda parte: 20 preguntas sobre un supuesto que eliges entre dos, uno de los bloques II y III y otro de los bloques II y IV. Cada error resta un tercio de acierto. Cada parte vale 50 puntos y necesitas 25 en las dos.'},
 c2:{t:'Auxiliar Administrativo del Estado',s:'28 temas. Convocatoria: BOE de 26/11/2026',ex:{min:110,parts:[{n:'Organización pública',g:[0],c:30},{n:'Psicotécnicos',psi:1,c:30},{n:'Actividad administrativa y ofimática',g:[1],c:50}]},
  info:'Ejercicio único de 110 minutos. Primera parte: 30 preguntas de organización pública y 30 psicotécnicas. Segunda parte: 50 de actividad administrativa y ofimática. Cada error resta un tercio de acierto, y hay que alcanzar el mínimo en las dos partes.'}};
let op='a2';try{const o=localStorage.getItem('opo-actual');if(OPS[o])op=o}catch(e){}
let view='teoria',thTopic=null,tmSel=null,quiz=null,size=30,filt='',tick=0;

/* ---- modelo común de temas ---- */
const M={};
// En simulacros y tests al azar, las preguntas propias cuya respuesta correcta es la más larga salen menos: así no se acierta por longitud, como en un examen real
const lng=q=>{if(q.of||q.src||!Array.isArray(q.o))return 0;const l=q.o.map(x=>String(x).length);return l[q.a]/Math.max(...l.filter((_,i)=>i!==q.a))};
const obv=q=>lng(q)>1.6&&String(q.o[q.a]).length>40?1:0;
const fair=a=>a.map(q=>[Math.random()*(obv(q)?50:lng(q)>1.15?3:1),q]).sort((x,y)=>x[0]-y[0]).map(x=>x[1]);
// Preguntas oficiales antiguas sobre normas ya derogadas: siguen en los tests oficiales, avisadas, pero no salen en simulacros ni tests al azar
const OLDT=/(^|\D)(15\/1999|1720\/2007|11\/2007|59\/2003|1671\/2009|9\/2014)\b/;
const OLDN=/(^|\D)(15\/1999|1720\/2007|11\/2007|59\/2003|1671\/2009|6\/1997|30\/1992|3\/2010)\b/;
const fresh=qs=>qs.filter(q=>!q.old);
/* exámenes oficiales de C1, C2 y A1 */
let OF={q:[],cx:[],ex:[],m:new Map()},exSel=null;
const isOf=q=>q.id&&q.id.startsWith('o-');
// Exámenes oficiales del A2: se montan con las preguntas del banco, en su orden original. Desde 2019, el número final del id es su posición y las 100 y siguientes son de reserva
function a2Exams(){const by=new Map();for(const q of DB.questions)if(q.of){OF.m.set(q.id,q);if(!by.has(q.src))by.set(q.src,[]);by.get(q.src).push(q)}
 const L=[...by].map(([s,qs])=>{const y=+(/20\d\d/.exec(s)||[0])[0],mod=y>=2019,res=q=>mod&&+q.id.slice(13)>=100,n=s.replace(/^GSI /,''),a=qs.filter(q=>!res(q)).map(q=>q.id);
  return {op:'a2',n:n[0].toUpperCase()+n.slice(1),y,prom:/promoción/i.test(s),miss:mod?Math.max(0,100-a.length):null,p:[{n:'Cuestionario',q:a,r:qs.filter(res).map(q=>q.id),x:0}],s:[]}});
 OF.ex.push(...L.sort((a,b)=>b.y-a.y))}
const isCx=q=>q.sup!=null||q.cx!=null&&q.op==='c1';
const noSc=q=>q.psi||isOf(q)&&!q.tp&&!isCx(q);
// Supuestos del C1: no salen en los tests por tema, pero sus fallos sí van a Errores
let SUPA=null;
const supAll=()=>op!=='c1'?[]:SUPA||(SUPA=NX.sup.flatMap((_,i)=>supQ(i)).concat(OF.q.filter(isCx)));
const errAll=()=>all().concat(supAll());
const mq=(q,s)=>isOf(q)?esc(s):md(s);
const FIJA=/\b[abcd]\) (y|o) |respuestas? [abcd]\b|\b[ABCD]\) y |opciones? [abcd]\b|anteriores|^ambas/i;
const old1=q=>q.old===2?'. <b>Puede estar desfasada</b>, la norma o el producto han cambiado':q.old?'. <b>Norma ya derogada</b>, solo como referencia':'';
function build(){
 for(const t of DB.temario)if(NX.sp[t.c]&&!t.sp){t.sp=1;t.w+=NX.sp[t.c].w}
 const g2=[];DB.temario.forEach(t=>{const g=ROM.indexOf(t.c.split('.')[0]);(g2[g]=g2[g]||[]).push(t)});
 M.a2={g:ROM.map((r,i)=>({n:DB.blocks[i+1],k:'Bloque '+r})),t:DB.temario.map(t=>({id:t.c,num:t.c.split('.')[1],n:t.n,short:t.n.split(/\.\s/)[0].replace(/\.$/,''),g:ROM.indexOf(t.c.split('.')[0]),r:[t.c],u:[],top:[t.t],w:t.w}))};
 const W=Object.fromEntries(DB.temario.map(t=>[t.c,t.w]));
 for(const o of['a1','c1','c2']){const src=NX.op[o];let lo=0;const G=src.g.map(([n,hi])=>{const x={n,lo:lo+1,hi};lo=hi;return x});
  M[o]={g:G.map(x=>({n:x.n,k:`Temas ${x.lo} a ${x.hi}`})),t:src.t.map((t,i)=>({id:String(i+1),num:i+1,n:t.n,short:t.n,g:G.findIndex(x=>i+1<=x.hi),r:t.r,u:t.u,top:t.t,k:t.k,qu:t.qu,
   w:t.u.reduce((a,u)=>a+NX.u[u].w,0)+t.r.reduce((a,c)=>a+W[c],0)}))};
  const nx=new Set((NX.nx||{})[o]);const seen=new Map(),txt=new Map();const T=q=>{let s=txt.get(q.id);if(s==null)txt.set(q.id,s=plain(q.q+' '+q.o.join(' ')));return s};
  for(const t of M[o].t){const re=t.k&&new RegExp(t.k);
   t.own=NX.q.filter(q=>t.u.includes(q.u)||q.u===t.qu);t.ofi=OF.q.filter(q=>q.op===o&&q.tp===t.num);
   t.rel=t.top.length?DB.questions.filter(q=>!q.old&&!nx.has(q.id)&&t.top.includes(q.t)&&(!re||re.test(T(q)))):[];
   t.qs=t.own.concat(t.ofi,t.rel);for(const q of t.qs)if(!seen.has(q.id))seen.set(q.id,{q,t})}
  M[o].all=[...seen.values()].map(x=>x.q);M[o].home=new Map([...seen].map(([k,v])=>[k,v.t]))}
}
const T=()=>M[op].t,tema=id=>T().find(t=>t.id===id);
const all=()=>op==='a2'?DB.questions.concat(st.imp):M[op].all;
const tname=id=>(DB.topics.find(t=>t.id===id)||{n:'Sin tema'}).n;
const qname=q=>q.psi||(q.cx!=null?OF.cx[q.cx].n:isOf(q)&&!q.tp?'Psicotécnico':'')||(q.sup!=null?NX.sup[q.sup].n:'')||(op==='a2'?tname(q.t):(M[op].home.get(q.id)||{n:''}).n);
const rk=id=>op+':'+id,isRd=id=>!!st.rd[rk(id)];
function errCount(t){return errAll().filter(q=>st.err[q.id]&&(t==null||q.t===t)).length}
const pct=qs=>{let ok=0,n=0;for(const q of qs){const x=st.stat[q.id];if(x){ok+=x.ok;n+=x.ok+x.ko}}return n?Math.round(ok*100/n):null};
const topicStats=t=>pct(all().filter(q=>q.t===t));
const mins=w=>Math.max(1,Math.round((w||0)/150));
const pl=(n,a,b)=>`${n.toLocaleString('es-ES')} ${n===1?a:b}`;

function chrome(){document.body.dataset.op=op;document.body.classList.toggle('busy',!!(quiz||thTopic!=null||tmSel!=null));
 for(const b of document.querySelectorAll('.ops button'))b.setAttribute('aria-pressed',b.dataset.op===op);
 for(const b of document.querySelectorAll('nav button')){const on=b.dataset.v===view;if(on)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current');if(b.dataset.only)b.hidden=b.dataset.only!==op}
 const n=errCount(),b=$('nerr');b.hidden=!n;b.textContent=n}
const go=()=>{hush();render();scrollTo(0,0);app.focus({preventScroll:true})};
function setView(v){view=v;cs=null;exSel=null;quiz=null;thTopic=null;tmSel=null;filt='';go()}
function setOp(o){op=o;try{localStorage.setItem('opo-actual',o)}catch(e){}
 const b=document.querySelector(`nav button[data-v="${view}"]`);if(b&&b.dataset.only&&b.dataset.only!==o)view='teoria';setView(view)}
function render(){clearInterval(tick);chrome();
 if(quiz)return renderQuiz();
 ({teoria:renderTeoria,temas:renderTemas,errores:renderErrores,simulacro:renderSim,importar:renderImport,psico:renderPsico})[view]()}

const md=s=>esc(s).replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>');
const meter=p=>p!=null?`<div class="meter"><i style="width:${p}%"></i></div>`:'';
const acc=p=>p!=null?`, ${p} % de acierto`:'';
const row=(attr,b,s,go,p)=>`<button class="row" ${attr}><div><b>${b}</b><span>${s}</span>${meter(p)}</div><span class="go">${go}</span></button>`;

/* ---- temario ---- */
const li=l=>l.map(i=>typeof i=='string'?`<li>${md(i)}</li>`:`<li>${md(i.t)}<ul>${i.s.map(x=>`<li>${md(x)}</li>`).join('')}</ul></li>`).join('');
function renderTx(x,p='sx'){return (x.length>2?`<details class="toc"><summary>Índice: ${x.length} apartados</summary><ul>${x.map((s,i)=>`<li><a href="#${p}${i}">${esc(s.h)}</a></li>`).join('')}</ul></details>`:'')+x.map((s,i)=>`<h3 id="${p}${i}">${esc(s.h)}</h3>${s.b.map(b=>b.p?`<p>${md(b.p)}</p>`:b.h4?`<h4>${esc(b.h4)}</h4>`:b.c?`<pre class="cod" tabindex="0">${esc(b.c)}</pre>`:`<ul>${li(b.l)}</ul>`).join('')}`).join('')}
const TXC={};
function loadTema(c,el,p){const put=x=>{if(el.isConnected)el.innerHTML=renderTx(x,p)};
 if(TXC[c])return put(TXC[c]);
 fetch('temario/'+encodeURIComponent(c)+'.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(x=>{if(NX.sp[c])x=x.concat(NX.sp[c].x);TXC[c]=x;put(x)}).catch(()=>{el.innerHTML='<p class="note">No se pudo cargar el tema. Comprueba la conexión y vuelve a abrirlo.</p>'})}
/*VIDEOS*/
const MED=window.opoMedia={};
function unitVid(k){const u=NX.u[k],f='n-'+k;if(!u.v)return ttsRow(k);
 const fig=(url,f,m,t)=>{MED[f]=url;return `<figure class="vid"><figcaption>${esc(t)}, ${m} min</figcaption><video controls preload="none" playsinline src="${esc(url)}" data-aud="${f}" data-title="${esc(u.n)}"></video><div class="vacts"><button class="chip pri" data-listen="${f}" data-title="${esc(u.n)}">${IC.head}Escuchar en segundo plano</button>${canPip?`<button class="chip" data-pip="0">${IC.pip}Ventana flotante</button>`:''}</div></figure>`};
 return `<section class="vids" aria-label="Vídeos del tema">${fig(u.v,f,u.m,u.v2?'Vídeo narrado, primera parte':'Vídeo narrado')}${u.v2?fig(u.v2,f+'-2',u.m2,'Segunda parte'):''}${ttsRow(k,1)}</section>`}
function groupList(f){const G=M[op].g,ts=T(),fq=plain(f.trim());
 if(fq){const r=ts.filter(t=>plain(t.num+' '+t.n).includes(fq));return r.length?`<div class="list">${r.map(tRow).join('')}</div>`:`<p class="note">Ningún tema contiene «${esc(f)}». Prueba con otra palabra.</p>`}
 const nx=ts.find(t=>!isRd(t.id)),og=nx?nx.g:0;
 return G.map((g,i)=>{const x=ts.filter(t=>t.g===i),d=x.filter(t=>isRd(t.id)).length;return `<details class="grp" ${i===og?'open':''}><summary><div>${esc(g.n)}</div><span>${d} de ${x.length}</span></summary><div class="list">${x.map(tRow).join('')}</div></details>`}).join('')}
const tRow=t=>`<button class="row num" data-th="${esc(t.id)}"><span class="bub ${isRd(t.id)?'on':''}" aria-hidden="true">${t.num}</span><div><b>${esc(t.short)}</b><span>${mins(t.w)} min de lectura${isRd(t.id)?', estudiado':''}</span></div></button>`;
function renderTeoria(){
 if(thTopic!=null)return renderTema(tema(thTopic));
 const ts=T(),d=ts.filter(t=>isRd(t.id)).length,o=OPS[op],nx=tema(st.last[op])&&!isRd(st.last[op])?tema(st.last[op]):ts.find(t=>!isRd(t.id));
 app.innerHTML=`<section class="sheet"><h2>${esc(o.t)}</h2><p>${esc(o.s)}</p>
 <div class="dots" role="img" aria-label="${d} de ${ts.length} temas estudiados">${M[op].g.map((g,i)=>`<div>${ts.filter(t=>t.g===i).map(t=>`<i class="${isRd(t.id)?'on':''}"></i>`).join('')}</div>`).join('')}</div>
 <div class="cont">${nx?`<p><b>${d?'Sigue por el tema':'Empieza por el tema'} ${esc(op==='a2'?nx.id:nx.num)}</b>${esc(nx.short)}</p><button class="btn" data-th="${esc(nx.id)}">Leer el tema</button>`:'<p><b>Has estudiado todo el temario</b>Es buen momento para un simulacro.</p>'}</div></section>
 <label class="find">Buscar un tema<input type="search" id="find" value="${esc(filt)}" placeholder="Por ejemplo: ${op==='c2'?'Excel':op==='a1'?'blockchain':op==='c1'?'disparadores':'UML'}" autocomplete="off"></label><div id="tl">${groupList(filt)}</div>${bkBox()}<p class="legal"><a href="privacidad.html">Privacidad</a><a href="condiciones.html">Condiciones de uso</a></p>`}
/* repaso final: cada pregunta del tema convertida en dato para leer */
const RX={'IV.9':['lan','snmp'],'II.12':['itil','atenc'],'IV.2':['sgbd'],'II.11':['audi'],'IV.13':['int'],'II.10':['riesgo'],'IV.16':['video'],'II.6':['soa'],'I.10':['eni'],'II.9':['marc'],'IV.8':['wifi']};
function repQs(t){const X=op==='a2'?RX[t.id]:null,own=op==='a2'?DB.questions.filter(q=>!q.old&&(NX.hm[q.id]?NX.hm[q.id]===t.id:q.t===t.top[0])).concat(X?NX.q.filter(q=>X.includes(q.u)):[]):t.qs;const seen=new Set(),out=[];
 for(const q of own){const k=plain(q.q)+'|'+plain(q.o[q.a]);if(!seen.has(k)){seen.add(k);out.push(q)}}return out}
function repBox(t){const n=repQs(t).length;return n?`<details class="rep" id="rep"><summary>Repaso final: ${n} datos que te pueden preguntar<small>Cada pregunta del tema con su respuesta, para leer del tirón</small></summary><div></div></details>`:''}
function repList(t){const qs=repQs(t),f=(h,l)=>l.length?`<h3>${h} (${l.length})</h3><ol>${l.map(q=>`<li><span>${md(q.q)}</span> <b>${md(q.o[q.a])}</b>${q.e&&plain(q.e)!==plain(q.o[q.a])?`<small>${md(q.e)}</small>`:''}</li>`).join('')}</ol>`:'';
 return f('Han caído en exámenes oficiales',qs.filter(q=>q.of))+f('El resto del tema',qs.filter(q=>!q.of))}
function renderTema(t){const TM=DB.temario,ts=T(),i=ts.indexOf(t),nx=ts[i+1];st.last[op]=t.id;save();
 const refs=t.r.map(c=>TM.find(x=>x.c===c)),us=t.u.map(u=>NX.u[u]),only=op==='a2'||(!us.length&&refs.length===1);
 const keys=us.map(u=>({h:u.n,i:u.k})).concat(refs.flatMap(r=>r.s));
 app.innerHTML=`<div class="qtop"><button id="thback">Todos los temas</button><a class="jump" href="#keys">Puntos clave</a><a class="jump" href="#rep">Repaso final</a></div>
 <article class="th"><p class="qtheme">${esc(M[op].g[t.g].n)}. Tema ${t.num}. ${mins(t.w)} min de lectura</p><h2 class="tht">${esc(t.n)}</h2>
 ${us.map((u,k)=>`${us.length>1?`<h2 class="un">${esc(u.n)}</h2>`:''}${unitVid(t.u[k])}${renderTx(u.x,'u'+k+'x')}`).join('')}
 ${only?vidsOf(t.r[0])+ttsRow('t:'+t.r[0],vidsOf(t.r[0])?1:0)+`<div data-tx="${esc(t.r[0])}"><p class="note">Cargando el tema…</p></div>`:refs.map((r,k)=>`<details class="ref" data-ref="${esc(r.c)}" ${!us.length&&!k?'open':''}><summary>${esc(r.n.split(/\.\s/)[0].replace(/\.$/,''))}<small>Temario común con el A2, tema ${esc(r.c)}. ${mins(r.w)} min de lectura</small></summary><div>${vidsOf(r.c)}${ttsRow('t:'+r.c,vidsOf(r.c)?1:0)}<div data-tx="${esc(r.c)}"><p class="note">Cargando el tema…</p></div></div></details>`).join('')}
 </article>${repBox(t)}<section class="keys" id="keys"><h2>Puntos clave para repasar</h2>${keys.map(s=>`<h3>${esc(s.h)}</h3><ul>${s.i.map(x=>`<li>${md(x)}</li>`).join('')}</ul>`).join('')}</section>
 <div class="bar"><button class="btn" data-rd="${esc(t.id)}" aria-pressed="${isRd(t.id)}">${isRd(t.id)?'Quitar de estudiados':'Marcar como estudiado'}</button><button class="btn alt" data-tm="${op==='a2'?t.top[0]:esc(t.id)}">Hacer un test</button>${nx?`<button class="btn alt" data-th="${esc(nx.id)}">Tema siguiente</button>`:''}</div>`;
 const load=el=>{if(!el.dataset.on){el.dataset.on=1;loadTema(el.dataset.tx,el,'r'+el.dataset.tx.replace('.','-')+'x')}};
 const rp=$('rep');if(rp)rp.addEventListener('toggle',()=>{const d=rp.lastElementChild;if(rp.open&&!d.innerHTML)d.innerHTML=repList(t)});
 if(only)load(app.querySelector('[data-tx]'));
 for(const d of app.querySelectorAll('.ref')){const f=()=>d.open&&load(d.querySelector('[data-tx]'));d.addEventListener('toggle',f);f()}}

/* ---- lectura con la voz del dispositivo, para temas sin audio ---- */
const TTS='speechSynthesis' in window&&'SpeechSynthesisUtterance' in window;
let say=null;st.sp=st.sp||{};
const sayLbl=k=>st.sp[k]?'Seguir leyendo el texto en voz alta':'Leer el texto en voz alta';
const ttsRow=(k,rec)=>TTS?`<div class="vacts" style="margin:8px 0 16px"><button class="chip" data-say="${esc(k)}">${IC.head}${sayLbl(k)}</button></div>${rec?'<p class="mut" style="margin-top:0">Las grabaciones son un resumen anterior y no recogen las últimas correcciones. Este botón lee el texto completo y al día con la voz de tu dispositivo. Si algo no coincide, vale el texto.</p>':''}`:rec?'<p class="mut">Las grabaciones son un resumen y no recogen las últimas correcciones. Si algo no coincide, vale el texto.</p>':'';
function hush(){if(say){say=null;speechSynthesis.cancel();for(const b of document.querySelectorAll('[data-say]'))b.lastChild.textContent=sayLbl(b.dataset.say)}}
const sayClean=t=>t.replace(/`([^`]+)`/g,(m,c)=>c.length<16?c:'el ejemplo del texto').replace(/\*/g,'').replace(/\barts\. /g,'artículos ').replace(/\bart\. /g,'artículo ').replace(/\bRDL\b/g,'Real Decreto Ley').replace(/\bRD\b/g,'Real Decreto').replace(/\bLO\b/g,'Ley Orgánica').replace(/\bn\.º /g,'número ');
/* frases cortas: algunos navegadores cortan las lecturas largas */
function sayCut(t){const o=[];let c='';for(const f of sayClean(t).replace(/([.;:?!]) +/g,'$1\n').split('\n').flatMap(f=>f.length>220?f.replace(/, /g,',\n').split('\n'):f)){if(c&&(c+' '+f).length>220){o.push(c);c=f}else c=c?c+' '+f:f}if(c.trim())o.push(c);return o}
async function sayText(k){let n,x,p;
 if(k.startsWith('t:')){const c=k.slice(2),r=DB.temario.find(y=>y.c===c);n=r.n;p=r.s.flatMap(y=>[y.h,...y.i]);x=TXC[c];if(!x){const q=await fetch('temario/'+encodeURIComponent(c)+'.json');if(!q.ok)throw 0;x=await q.json();if(NX.sp[c])x=x.concat(NX.sp[c].x);TXC[c]=x}}
 else{const u=NX.u[k];n=u.n;x=u.x;p=u.k}
 const L=[n];for(const s of x){L.push(s.h);for(const b of s.b)L.push(...(b.l?b.l.flatMap(y=>typeof y==='string'?y:[y.t,...y.s]):[b.p||b.h4||'Mira el ejemplo de código en pantalla.']))}
 return L.concat('Puntos clave',p).flatMap(sayCut)}
async function speak(b){const id=b.dataset.say,on=say===id;hush();if(on)return;say=id;b.lastChild.textContent='Parar la lectura';let L;
 try{L=await sayText(id)}catch(e){hush();return}
 if(say!==id)return;
 const V=speechSynthesis.getVoices(),v=V.find(x=>/^es[-_]ES/i.test(x.lang))||V.find(x=>/^es/i.test(x.lang));let i=st.sp[id]||0;if(i>=L.length)i=0;
 const nx=()=>{if(say!==id)return;if(i>=L.length){delete st.sp[id];save();return hush()}if(i)st.sp[id]=i;if(i%5===0)save();const a=new SpeechSynthesisUtterance(L[i++]);a.lang='es-ES';if(v)a.voice=v;a.onend=nx;a.onerror=()=>{if(say===id)hush()};speechSynthesis.speak(a)};nx()}

/* ---- copia de seguridad del progreso ---- */
let bkIn=null;
const BKD='opo-copia',isO=x=>x&&typeof x==='object'&&!Array.isArray(x);
const bkSum=s=>`${pl(Object.keys(s.stat).length,'pregunta practicada','preguntas practicadas')}, ${pl(Object.keys(s.err).length,'fallo pendiente','fallos pendientes')} y ${pl(Object.keys(s.rd).length,'tema estudiado','temas estudiados')}`;
function bkBox(){let d='';try{d=localStorage.getItem(BKD)||''}catch(e){}
 return `<details class="alt" id="bk"><summary>Copia de seguridad de tu progreso</summary><p class="note">Tu progreso se guarda solo en este navegador. Descarga una copia para no perderlo o para pasarlo a otro dispositivo. Incluye las cuatro oposiciones, las preguntas importadas y los borradores de los supuestos.</p><p class="note" id="bkd">${d?'Última copia en este dispositivo: '+esc(d)+'.':'Todavía no has hecho ninguna copia en este dispositivo.'}</p><div class="bar"><button class="btn" id="bkout">Descargar una copia</button><button class="btn alt" id="bkpick">Restaurar una copia</button><input type="file" id="bkfile" accept="application/json,.json" hidden></div><div id="bkmsg" role="status"></div></details>`}
function bkOut(){const casos={};try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k.startsWith('opo-caso-'))casos[k]=JSON.parse(localStorage.getItem(k))}}catch(e){}
 const now=new Date(),a=document.createElement('a'),u=URL.createObjectURL(new Blob([JSON.stringify({app:'oposiciones',v:1,fecha:now.toISOString(),op,st,casos})],{type:'application/json'}));
 a.href=u;a.download=`oposiciones-copia-${now.getFullYear()}-${String(now.getMonth()+1).padStart(2,'0')}-${String(now.getDate()).padStart(2,'0')}.json`;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),6e4);
 const f=now.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'});try{localStorage.setItem(BKD,f)}catch(e){}
 $('bkd').textContent='Última copia en este dispositivo: '+f+'.';$('bkmsg').innerHTML='<p class="msg">Copia descargada. Guárdala fuera de este dispositivo, por ejemplo en tu correo o en la nube.</p>'}
// Se queda solo con lo que la app entiende, por si el archivo está tocado o es de otra cosa
function bkClean(x){if(!isO(x)||x.app!=='oposiciones'||!isO(x.st))throw 0;const s=x.st,N=v=>Math.max(0,Math.floor(+v)||0),flags=o=>Object.fromEntries(Object.keys(isO(o)?o:{}).filter(k=>o[k]).map(k=>[k,1])),r={err:flags(s.err),rd:flags(s.rd),stat:{},sp:{},last:{},imp:[]};
 for(const [k,v] of Object.entries(isO(s.stat)?s.stat:{}))if(isO(v))r.stat[k]={ok:N(v.ok),ko:N(v.ko)};
 for(const [k,v] of Object.entries(isO(s.sp)?s.sp:{}))r.sp[k]=N(v);
 for(const o in OPS)if(isO(s.last)&&typeof s.last[o]==='string')r.last[o]=s.last[o];
 if(s.dup)r.dup=N(s.dup);
 for(const q of Array.isArray(s.imp)?s.imp:[])if(isO(q)&&/^[\w-]+$/.test(q.id)&&typeof q.q==='string'&&Array.isArray(q.o)&&q.o.length===4&&[0,1,2,3].includes(q.a)){const y={...q,t:DB.topics.some(t=>t.id===+q.t)?+q.t:99,o:q.o.map(String)};for(const k of['e','src'])if(y[k]!=null)y[k]=String(y[k]);for(const k of['psi','sup','cx'])delete y[k];r.imp.push(y)}
 const casos={};for(const [k,v] of Object.entries(isO(x.casos)?x.casos:{}))if(/^opo-caso-[\w-]+$/.test(k)&&isO(v)&&Array.isArray(v.a)&&Array.isArray(v.r))casos[k]={a:v.a.map(z=>z==null?'':String(z)),r:v.r.map(N),...(v.end?{end:N(v.end)}:{})};
 const d=new Date(x.fecha);return {st:r,casos,op:OPS[x.op]?x.op:op,f:isNaN(d)?'':d.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'})}}
async function bkRead(f){bkIn=null;const m=$('bkmsg');try{bkIn=bkClean(JSON.parse(await f.text()))}catch(e){m.innerHTML='<p class="msg">Ese archivo no es una copia de esta app. Elige uno que se llame «oposiciones-copia» y acabe en .json.</p>';return}
 m.innerHTML=`<div class="empty"><p><b>Copia${bkIn.f?' del '+esc(bkIn.f):''}:</b> ${bkSum(bkIn.st)}.</p><p><b>Ahora tienes:</b> ${bkSum(st)}.</p><p>Al restaurarla, la copia sustituye a lo que tienes ahora y no se puede deshacer.</p><div class="bar"><button class="btn" id="bkyes">Sustituir por la copia</button><button class="btn alt" id="bkno">Cancelar</button></div></div>`}
function bkPut(){const b=bkIn;if(!b)return;const old={};try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k===KEY||k===SIM||k==='opo-actual'||k.startsWith('opo-caso-'))old[k]=localStorage.getItem(k)}
  for(const k in old)localStorage.removeItem(k);localStorage.setItem(KEY,JSON.stringify(b.st));localStorage.setItem('opo-actual',b.op);for(const k in b.casos)localStorage.setItem(k,JSON.stringify(b.casos[k]))}
 catch(e){try{for(const k in b.casos)localStorage.removeItem(k);for(const k in old)localStorage.setItem(k,old[k])}catch(_){}$('bkmsg').innerHTML='<p class="msg">No se pudo restaurar: este navegador no deja guardar más datos. Tu progreso sigue como estaba.</p>';return}
 location.reload()}

/* ---- tests por tema ---- */
const offOf=t=>DB.questions.filter(q=>q.of&&q.t===t).concat(st.imp.filter(q=>q.t===t));
function pracOf(t){const qs=DB.questions.filter(q=>!q.of&&q.t===t).sort((a,b)=>+a.id.slice(1)-+b.id.slice(1)),r=[];for(let i=0;i+30<=qs.length;i+=30)r.push(qs.slice(i,i+30));return r}
const chunk=qs=>{const r=[];for(let i=0;i<qs.length;i+=30)r.push(qs.slice(i,i+30));return r};
const grp=(n,s,h,o)=>h?`<details class="grp" ${o?'open':''}><summary><div>${esc(n)}</div><span>${s}</span></summary><div class="list">${h}</div></details>`:'';
function renderTemas(){
 if(tmSel!=null)return op==='a2'?tmA2(+tmSel):tmNew(tema(String(tmSel)));
 if(op==='a2'){
  app.innerHTML=`<h2 style="margin-top:0">Tests por tema<small>Preguntas reales del INAP y tests de práctica de 30</small></h2>`+[1,2,3,4].map(b=>{const x=DB.topics.filter(t=>t.b==b);return grp(DB.blocks[b],pl(x.length,'tema','temas'),x.map(t=>{const p=topicStats(t.id);return row(`data-tm="${t.id}"`,esc(t.n),`${pl(offOf(t.id).length,'pregunta oficial','preguntas oficiales')}, ${pl(pracOf(t.id).length,'test','tests')} de práctica${acc(p)}`,'Abrir',p)}).join('')+row(`data-start="bloque" data-b="${b}"`,'Test de todo el bloque','30 preguntas al azar','Empezar'),b===1)}).join('')+
  (all().some(q=>q.t===99)?grp('Sin tema asignado','',row('data-tm="99"','Preguntas importadas sin tema',pl(offOf(99).length,'pregunta','preguntas'),'Abrir')):'');return}
 app.innerHTML=`<h2 style="margin-top:0">Tests por tema<small>Preguntas reales de los exámenes del ${op.toUpperCase()}, propias de cada tema y del banco del A2 sobre la misma materia</small></h2>`+M[op].g.map((g,i)=>{const x=T().filter(t=>t.g===i);
  return grp(g.n,pl(x.length,'tema','temas'),x.map(t=>{const p=pct(t.qs);return row(`data-tm="${t.id}"`,`${t.num}. ${esc(t.short)}`,pl(t.qs.length,'pregunta','preguntas')+(t.ofi.length?`, ${t.ofi.length} oficiales`:'')+acc(p),'Abrir',p)}).join('')+row(`data-start="grupo" data-b="${i}"`,'Test de todo el bloque','30 preguntas al azar','Empezar'),i===0)}).join('')}
function tmA2(t){const off=offOf(t),pr=pracOf(t),po=pct(off);
 app.innerHTML=`<div class="qtop"><button id="tmback">Todos los temas</button></div><div class="th"><h2 class="tht">${esc(tname(t))}</h2></div>
 <h2>Test oficial<small>Preguntas reales de los exámenes del INAP (2008-2025)</small></h2>`+(off.length?`<div class="list">${chunk(off).map((qs,k)=>{const p=pct(qs);return row(`data-start="oficial" data-t="${t}" data-k="${k}"`,`Test oficial ${k+1}`,pl(qs.length,'pregunta','preguntas')+acc(p),'Empezar',p)}).join('')}${row(`data-start="oficialr" data-t="${t}"`,'Todas en orden aleatorio',pl(off.length,'pregunta oficial','preguntas oficiales')+acc(po),'Empezar',po)}</div>`:'<p class="note">Todavía no hay preguntas oficiales de este tema.</p>')+
 (t===99?'':`<h2>Tests de práctica<small>${pl(pr.length,'test','tests')} de 30 preguntas</small></h2><div class="list">${pr.map((qs,k)=>{const p=pct(qs);return row(`data-start="prac" data-t="${t}" data-k="${k}"`,`Test ${k+1}`,'30 preguntas'+acc(p),'Empezar',p)}).join('')}</div>`)}
function tmNew(t){const sec=(h,s,qs,k)=>qs.length?`<h2>${h}<small>${s}</small></h2><div class="list">${chunk(qs).map((x,i)=>{const p=pct(x);return row(`data-start="nt" data-t="${t.id}" data-src="${k}" data-k="${i}"`,`Test ${i+1}`,pl(x.length,'pregunta','preguntas')+acc(p),'Empezar',p)}).join('')}</div>`:'';
 const of=t.rel.filter(q=>q.of),pr=t.rel.filter(q=>!q.of);
 app.innerHTML=`<div class="qtop"><button id="tmback">Todos los temas</button><button data-th="${t.id}">Leer el tema</button></div><div class="th"><p class="qtheme">Tema ${t.num}</p><h2 class="tht">${esc(t.n)}</h2></div>`+
 sec('Han caído en el examen',`Preguntas reales del INAP para el ${op.toUpperCase()}`,t.ofi,'ofi')+sec('Preguntas del tema','Preparadas para este temario',t.own,'own')+sec('Preguntas oficiales relacionadas','De exámenes del INAP para el A2 sobre la misma materia',of,'of')+sec('Más práctica','Del banco del A2 sobre la misma materia',pr,'pr')}

function renderErrores(){const tot=errCount();
 if(!tot){app.innerHTML=`<div class="empty"><p>No tienes preguntas falladas pendientes en el ${op.toUpperCase()}. Las que falles en los tests aparecerán aquí para repasarlas.</p><button class="btn" data-go="temas">Elegir un test</button></div>`;return}
 const by=new Map();for(const q of errAll())if(st.err[q.id]){const k=isCx(q)?'sup':op==='a2'?q.t:(M[op].home.get(q.id)||{}).id;by.set(k,(by.get(k)||0)+1)}
 app.innerHTML=`<h2 style="margin-top:0">${pl(tot,'pregunta','preguntas')} por repasar<small>Cuando aciertas una aquí, sale de la lista</small></h2><div class="bar"><button class="btn" data-start="err">Repasar ${tot>1?'todas':'la pregunta'}</button></div><div class="list">${[...by].map(([k,n])=>row(`data-start="err" data-t="${k}"`,esc(k==='sup'?'Supuestos prácticos':op==='a2'?tname(k):tema(k).n),`${n} por repasar`,'Repasar')).join('')}</div>`}

/* ---- simulacro ---- */
const poolPart=p=>op==='a2'||!p.g?all():[...new Set(T().filter(t=>p.g.includes(t.g)).flatMap(t=>t.qs))];
// Reparto equilibrado: una pregunta por tema en cada vuelta
const supQ=i=>NX.sup[i].q.map(q=>({...q,sup:i}));
const caso=q=>{if(q.sup==null&&q.cx==null)return '';const s=q.cx!=null?OF.cx[q.cx]:NX.sup[q.sup],o=$('caso'),mo=q.cx!=null?esc:md;return `<details class="hoja" id="caso" style="margin:0 0 18px" ${!o||o.open?'open':''}><summary>${q.cx!=null?'':'Supuesto: '}${esc(s.n)}</summary>${s.x.map(b=>b.p?`<p>${mo(b.p)}</p>`:b.i?`<figure class="cximg${b.w>700?' an':''}" tabindex="0"><img src="${b.i}" alt="${esc(b.a)}" width="${b.w}" height="${b.h}" loading="lazy"></figure>`:`<ul>${li(b.l)}</ul>`).join('')}</details>`};
function draw(p,n,used=new Set()){if(p.psi)return psico('mix',n);if(p.sup)return supQ(shuf(NX.sup.map((s,i)=>i).filter(i=>NX.sup[i].b===p.b))[0]);
 const ts=op==='a2'?DB.topics.filter(t=>t.id!==99).map(t=>fresh(all()).filter(q=>q.t===t.id)):T().filter(t=>p.g.includes(t.g)).map(t=>t.own.length?fair(t.own.concat(fresh(t.ofi))).concat(fair(t.rel)):fresh(t.qs));
 const bags=shuf(ts.filter(x=>x.length)).map(x=>op==='a2'?fair(x):[...x]),out=[];let go=true;
 while(out.length<n&&go){go=false;for(const b of bags){let q;while((q=b.shift())&&used.has(q.id));if(q){used.add(q.id);out.push(q);go=true;if(out.length===n)break}}}
 return shuf(out)}
let saved=null;try{saved=JSON.parse(localStorage.getItem(SIM)||'null')}catch(e){}
const keep=()=>{saved=quiz&&quiz.exam&&!quiz.done?{op,quiz}:null;try{saved?localStorage.setItem(SIM,JSON.stringify(saved)):localStorage.removeItem(SIM)}catch(e){}};
// Simulacro cuyo tiempo se agotó con la app cerrada o en otra pantalla: se corrige con lo que hubiera contestado
const late=()=>saved&&saved.quiz&&saved.quiz.end<=Date.now()&&saved.quiz.items.some(x=>x.pick!=null)&&OPS[saved.op]?saved:null;
function finishLate(){const s=late();if(!s)return;op=s.op;try{localStorage.setItem('opo-actual',op)}catch(e){}view='simulacro';cs=null;exSel=null;thTopic=null;tmSel=null;quiz=s.quiz;quiz.late=1;finish()}
/* ---- supuestos escritos: enunciado, borrador, solución y rúbrica ---- */
let cs=null;
const CK=i=>'opo-caso-'+NX.se[i].op+'-'+plain(NX.se[i].n).replace(/\W+/g,'-');
const cGet=i=>{try{return JSON.parse(localStorage.getItem(CK(i))||'null')||{a:[],r:[]}}catch(e){return CM[i]||{a:[],r:[]}}},CM={};
const cSet=(i,v)=>{CM[i]=v;try{localStorage.setItem(CK(i),JSON.stringify(v))}catch(e){}};
const RUB2=[1,2,3,4,5].map(n=>['Pregunta '+n+': conocimientos aplicados',6]).concat([['Capacidad de análisis',10],['Sistemática',5],['Expresión escrita',5]]);
const rub=e=>e.op==='a1'?e.q.map((q,k)=>['Apartado '+(k+1),+((/\((\d+) puntos\)/.exec(q.q)||[])[1]||20)]):RUB2,rMax=e=>rub(e).reduce((a,x)=>a+x[1],0),cMin=e=>e.op==='a1'?240:180;
const cTot=v=>[0,1,2,3,4,5,6,7].reduce((a,k)=>a+(+v.r[k]||0),0);
function caseList(){const L=NX.se.map((e,i)=>({e,i})).filter(x=>x.e.op===op);return L.length?`<h2>Supuestos prácticos por escrito<small>${op==='a2'?'Cinco preguntas y 180 minutos, como el segundo ejercicio':'Cinco apartados y 4 horas, como el segundo ejercicio'}</small></h2><div class="list">${L.map(({e,i})=>{const v=cGet(i),n=v.a.filter(x=>x&&x.trim()).length,t=cTot(v);return row(`data-case="${i}"`,esc(e.n),t?`Tu nota: ${t} de ${rMax(e)}`:n?`${n} de 5 preguntas con borrador`:'Con solución orientativa y rúbrica','Abrir')}).join('')}</div>`:''}
function renderCase(){const e=NX.se[cs],v=cGet(cs);
 const blk=b=>renderTx([{h:'',b}],'z').replace(/^<h3[^>]*><\/h3>/,'');
 app.innerHTML=`<div class="qtop"><button id="csback">Todos los supuestos</button><span id="csclk" class="note"></span></div><article class="th"><p class="qtheme">Supuesto práctico ${op.toUpperCase()}</p><h2 class="tht">${esc(e.n)}</h2>${blk(e.x)}
 <div class="bar" style="margin:18px 0"><button class="btn" id="csgo">${v.end&&v.end>Date.now()?'Reiniciar el tiempo':`Empezar con tiempo, ${cMin(e)/60} horas`}</button></div>
 <p class="note">Escribe primero tu respuesta y abre después la solución. El borrador se guarda solo en este dispositivo. En estos ejercicios no hay una única solución válida: compara el razonamiento, no las palabras.</p>
 ${e.q.map((q,k)=>`<section class="cq"><h3>Pregunta ${k+1}</h3><p><label for="ca${k}">${md(q.q)}</label></p><textarea id="ca${k}" data-ca="${k}" rows="6" placeholder="Tu respuesta">${esc(v.a[k]||'')}</textarea><details class="ref"><summary>Solución orientativa<small>Ábrela cuando hayas terminado</small></summary><div>${blk(q.r)}</div></details></section>`).join('')}
 <section class="cq"><h3>Corrígete</h3><p>${op==='a2'?'Criterios de la convocatoria del A2 de 26 de noviembre de 2026: 30 puntos por los conocimientos aplicados, 10 por el análisis, 5 por la sistemática y 5 por la expresión. Se aprueba con 25 de 50, según la nota que fije la Comisión.':'El ejercicio real del A1 celebrado en mayo de 2025 duró 4 horas y repartió 100 puntos: modelo lógico, 30; solución tecnológica, 20; seguridad, 10; planificación, 20; y mejoras, 20. Cada año puede cambiar. Aquí el aprobado orientativo está en 50.'}</p>
 ${rub(e).map(([n,m],k)=>`<div class="rub"><label for="cr${k}">${n}</label><select id="cr${k}" data-cr="${k}">${Array.from({length:m+1},(_,x)=>`<option ${x===(+v.r[k]||0)?'selected':''}>${x}</option>`).join('')}</select><span>de ${m}</span></div>`).join('')}<p id="cstot" class="cst" aria-live="polite"></p></section></article>`;
 const tot=()=>{const t=cTot(cGet(cs));$('cstot').textContent=`Total: ${t} de ${rMax(e)}. ${t>=rMax(e)/2?'Llegas al aprobado orientativo.':'Faltan '+(rMax(e)/2-t)+' puntos para '+rMax(e)/2+'.'}`};tot();renderCase.tot=tot;
 clearInterval(tick);const clkf=()=>{const x=$('csclk');if(!x||cs==null)return clearInterval(tick);const w=cGet(cs);if(!w.end){x.textContent='';return}const s=Math.round((w.end-Date.now())/1e3);x.textContent=s>0?`Quedan ${Math.floor(s/3600)} h ${Math.floor(s%3600/60)} min`:'Tiempo terminado'};clkf();tick=setInterval(clkf,5000)}
const PACE={a1:120/130,a2:1,c1:1.2,c2:1};
const exl=()=>OF.ex.map((e,i)=>({e,i})).filter(x=>x.e.op===op);
const exMin=(e,ps)=>Math.max(5,Math.round(ps.reduce((a,p)=>a+p.q.length,0)*(e.pi?90/62:PACE[op])));
const exT=e=>(e.op==='c1'?'TAI ':e.op==='c2'?'Auxiliar ':e.op==='a2'?'GSI ':'A1 TIC ')+e.n[0].toLowerCase()+e.n.slice(1);
const ofPsi=()=>{const s=new Set(OF.ex.filter(e=>e.op==='c2').flatMap(e=>e.p[0].q));return OF.q.filter(q=>q.op==='c2'&&!q.tp&&s.has(q.id))};
function examList(){const L=exl();if(!L.length)return '';const r=({e,i})=>{const n=e.p.reduce((a,p)=>a+p.q.length,0)+(e.s[0]?e.s[0].q.length:0),p=pct(e.p.flatMap(p=>p.q).map(id=>OF.m.get(id)));return row(`data-ofx="${i}"`,esc(e.n),pl(n,'pregunta','preguntas')+(e.miss?` de 100`:'')+(e.f?'. '+esc(e.f[0].toUpperCase()+e.f.slice(1)):'')+acc(p),'Abrir',p)};
 const oth=x=>x.e.pi||x.e.prom||/^Estab/.test(x.e.n),m=L.filter(x=>!oth(x)),z=L.filter(oth);
 return `<h2>Exámenes oficiales<small>Los que puso el INAP, con su plantilla de respuestas</small></h2><div class="list">${m.slice(0,4).map(r).join('')}</div>${grp('Exámenes anteriores',pl(m.length-4,'examen','exámenes'),m.slice(4).map(r).join(''))}${z.length?grp(op==='c2'?'Estabilización':'Promoción interna',pl(z.length,'examen','exámenes'),z.map(r).join('')):''}`}
function renderEx(){const e=OF.ex[exSel],i=exSel,R=(k,ps,b)=>{const n=ps.reduce((a,p)=>a+p.q.length,0);return row(`data-ofgo="${k}"`,b,`${pl(n,'pregunta','preguntas')}, ${exMin(e,ps)} minutos`,'Empezar')};
 const falt=e.p.concat(e.s).reduce((a,p)=>a+p.x,0),res=e.p.concat(e.s).map((p,k)=>[p,k]).filter(([p])=>p.r.length);
 const P=e.p.concat(e.s);
 app.innerHTML=`<div class="qtop"><button id="exback">Todos los simulacros</button></div><div class="th"><p class="qtheme">Examen oficial${e.f?'. '+esc(e.f[0].toUpperCase()+e.f.slice(1)):''}</p><h2 class="tht">${esc(exT(e))}</h2></div>
 <h2 style="margin-top:0">Con tiempo<small>Sin corrección hasta el final, al ritmo ${e.pi?'de la promoción interna':'de la convocatoria actual'}</small></h2><div class="list">${e.s.length?e.s.map((s,k)=>R('0,'+(e.p.length+k),[e.p[0],s],'Examen con el '+esc(s.n.split(':')[0].toLowerCase().replace(/ i+$/,x=>x.toUpperCase())+' ('+s.n.split(': ')[1]+')'))).join('')+R('0',[e.p[0]],'Solo la primera parte'):R(P.map((_,k)=>k).join(),P,'Examen completo')}</div>
 <h2>Para practicar<small>Con corrección al momento</small></h2><div class="list">${P.map((p,k)=>row(`data-ofpr="${k}"`,esc(p.n),pl(p.q.length,'pregunta','preguntas'),'Empezar')).join('')}${res.map(([p,k])=>row(`data-ofpr="${k}r"`,'Reserva '+(/^[SC]/.test(p.n)?'del ':'de la ')+esc(p.n.split(':')[0].toLowerCase().replace(/ i+$/,x=>x.toUpperCase())),pl(p.r.length,'pregunta','preguntas')+' que no llegaron a contar','Empezar')).join('')}</div>
 <p class="note">${op==='a2'?'Preguntas y respuestas de los exámenes del INAP que ya trae la app, en su orden. '+(e.miss?`A este examen le faltan ${e.miss} de sus 100 preguntas, así que la nota es orientativa. `:e.miss==null?'Puede faltar alguna pregunta del original. ':'')+'El tiempo es de un minuto por pregunta, como en la convocatoria actual.'+(e.y<2022?' Es un examen antiguo: algunas normas y tecnologías han cambiado desde entonces.':''):op==='a1'?'Preguntas del examen oficial según la recopilación de Preparatic, que agrupa por temas, quita las repetidas y a veces actualiza un enunciado o corrige la plantilla. Por eso puede haber menos que en el examen real.':'Preguntas y respuestas de la plantilla del INAP'+(e.y===2017?', en este caso la provisional':', la definitiva')+'. '+(falt?`Se ${falt===1?'ha quitado la anulada y su hueco lo ocupa una':'han quitado las anuladas y su hueco lo ocupan las'} de reserva, como en el examen real. `:'')}${e.y<2022?' Es un examen antiguo: algunas normas y versiones de programas han cambiado desde entonces.':''}</p>`}
function startOf(k){const e=OF.ex[exSel],P=e.p.concat(e.s),ps=k.split(',').map(x=>P[+x]),items=[];ps.forEach((p,i)=>p.q.forEach(id=>items.push({q:OF.m.get(id),ord:[0,1,2,3],pick:null,p:i})));
 quiz={exam:true,kind:'exam',title:exT(e),items,i:0,done:false,parts:ps.map(p=>({n:p.n})),pen:e.pi?4:3,end:Date.now()+exMin(e,ps)*6e4};keep();go()}
function pracOf1(k){const e=OF.ex[exSel],p=e.p.concat(e.s)[parseInt(k)],ids=/r$/.test(k)?p.r:p.q;quiz={kind:'ofx',title:exT(e),items:ids.map(id=>({q:OF.m.get(id),ord:[0,1,2,3],pick:null})),i:0,done:false};go()}
function renderSim(){if(cs!=null&&NX.se[cs].op===op)return renderCase();cs=null;if(exSel!=null&&OF.ex[exSel].op===op)return renderEx();exSel=null;const o=OPS[op],n=o.ex.parts.reduce((a,p)=>a+p.c,0);
 const sv=saved&&saved.op===op&&saved.quiz.end>Date.now()?saved:null,sx=late();
 app.innerHTML=`${sx?`<section class="sheet"><h2>Se acabó el tiempo de un simulacro</h2><p>${esc(sx.quiz.title)}: ${sx.quiz.items.filter(x=>x.pick!=null).length} de ${sx.quiz.items.length} contestadas. Tus respuestas están guardadas.</p><button class="btn" id="latex">Ver la corrección</button></section>`:''}${sv?`<section class="sheet"><h2>Tienes un simulacro a medias</h2><p>${sv.quiz.items.filter(x=>x.pick!=null).length} de ${sv.quiz.items.length} contestadas. El tiempo sigue corriendo: quedan ${Math.ceil((sv.quiz.end-Date.now())/6e4)} minutos.</p><button class="btn" id="resume">Continuar</button></section>`:''}
 <h2 style="margin-top:0">Simulacro de examen<small>Con tiempo, sin corrección hasta el final y con preguntas en blanco</small></h2>
 <p class="note">${esc(o.info)}</p>
 <div class="list">${op==='c1'?Object.entries(SUPN).map(([b,t])=>row(`data-exam="1" data-b="${b}"`,'Examen con supuesto de '+t.split(', ')[1],`100 preguntas, 120 minutos. Supuesto de los ${t.split(', ')[0]}`,'Empezar')).join('')+row('data-exam="1" data-b="no"','Solo la primera parte','80 preguntas, 96 minutos, al ritmo del examen','Empezar'):row('data-exam="1"','Examen completo',`${n} preguntas, ${o.ex.min} minutos`,'Empezar')}${op==='c1'?'':row('data-exam="0.5"','Medio examen',`${o.ex.parts.reduce((a,p)=>a+Math.round(p.c/2),0)} preguntas, ${o.ex.min/2} minutos`,'Empezar')}</div>${examList()}${op==='c1'?`<h2>Supuestos prácticos<small>Preparados para la app, 20 preguntas cada uno, corregidas al momento</small></h2><div class="list">${NX.sup.map((s,i)=>row(`data-start="sup" data-k="${i}"`,esc(s.n),'De los '+SUPN[s.b],'Empezar')).join('')}</div><p class="note">El INAP publica el examen real de la convocatoria anterior y sus respuestas: <a href="https://laadministracionaldia.inap.es/noticia.asp?id=1520923" target="_blank" rel="noopener">ver el aviso oficial</a>.</p>`:''}
 ${caseList()}
 <h2>Test rápido<small>Preguntas al azar de todo el temario, corregidas al momento</small></h2>
 <div class="seg" role="group" aria-label="Número de preguntas">${[30,50,100].map(n=>`<button data-size="${n}" aria-pressed="${size===n}">${n}</button>`).join('')}</div><button class="btn" data-start="rand">Empezar el test</button>`}
const item=q=>({q,ord:q.nb||q.of&&q.o.some(x=>FIJA.test(x))?[0,1,2,3]:shuf([0,1,2,3]),pick:null});
function startExam(f,b){const ex0=OPS[op].ex,ex=b==='no'?{min:96,parts:ex0.parts.slice(0,1)}:ex0,items=[],used=new Set();ex.parts.forEach((p,i)=>draw(p.sup?{...p,b}:p,Math.round(p.c*f),used).forEach(q=>items.push({...item(q),p:i})));
 quiz={exam:true,kind:'exam',title:'Simulacro '+op.toUpperCase(),items,i:0,done:false,end:Date.now()+ex.min*f*6e4};keep();go()}
function finish(){for(const x of quiz.items)if(x.pick!=null&&!noSc(x.q))score(x.q,x.ord[x.pick]===x.q.a);quiz.done=true;keep();save();go()}

/*PSICO*/
function renderPsico(){app.innerHTML=`<h2 style="margin-top:0">Psicotécnicos<small>30 de las 60 preguntas de la primera parte. Se generan al momento, así que nunca se repiten igual</small></h2><div class="list">${row('data-psi="mix"','Test mixto','20 preguntas de todos los tipos','Empezar')}${Object.entries(PSI).map(([k,v])=>row(`data-psi="${k}"`,v.n,v.d,'Empezar')).join('')}</div><h2>De exámenes oficiales<small>Los que puso el INAP entre 2017 y 2026, con sus tablas</small></h2><div class="list">${Array.from({length:Math.ceil(ofPsi().length/20)},(_,k)=>row(`data-start="ofps" data-k="${k}"`,'Test '+(k+1),pl(Math.min(20,ofPsi().length-k*20),'pregunta','preguntas'),'Empezar')).join('')}</div>`}

/* ---- test ---- */
function start(kind,el){let pool,title;const D=el.dataset;
 if(kind==='oficial'){const t=+D.t,k=+D.k;pool=(chunk(offOf(t))[k]||[]).slice();title=`${tname(t)}, test oficial ${k+1}`}
 else if(kind==='oficialr'){pool=shuf(offOf(+D.t));title=tname(+D.t)+', oficiales al azar'}
 else if(kind==='prac'){pool=shuf(pracOf(+D.t)[+D.k]||[]);title=`${tname(+D.t)}, test ${+D.k+1}`}
 else if(kind==='nt'){const t=tema(D.t),s=D.src==='own'?t.own:D.src==='ofi'?t.ofi:t.rel.filter(q=>D.src==='of'?q.of:!q.of);pool=shuf(chunk(s)[+D.k]||[]);title=t.n}
 else if(kind==='ofps'){pool=ofPsi().slice(+D.k*20,+D.k*20+20);title='Psicotécnicos de exámenes oficiales'}
 else if(kind==='sup'){pool=supQ(+D.k);title=NX.sup[+D.k].n}
 else if(kind==='bloque'){const b=+D.b,ids=new Set(DB.topics.filter(t=>t.b===b).map(t=>t.id));pool=shuf(fair(fresh(all()).filter(q=>ids.has(q.t))).slice(0,30));title='Bloque '+ROM[b-1]}
 else if(kind==='grupo'){pool=draw({g:[+D.b]},30);title=M[op].g[+D.b].n}
 else if(kind==='err'){const t=D.t;pool=shuf(all().filter(q=>st.err[q.id]&&(t==null||(op==='a2'?q.t===+t:(M[op].home.get(q.id)||{}).id===t))));if(t==null||t==='sup')pool=pool.concat(supAll().filter(q=>st.err[q.id]));title='Repaso de errores'}
 else{pool=shuf(fair(fresh(all())).slice(0,size));title='Test aleatorio'}
 if(!pool.length)return;quiz={kind:kind==='ofps'?'ofx':kind,title,items:pool.map(item),i:0,done:false};go()}
function renderQuiz(){if(quiz.done)return renderResult();if(quiz.exam)return renderExam();
 const it=quiz.items[quiz.i],q=it.q,n=quiz.items.length,ans=it.pick!=null,G=x=>x.ord[x.pick]===x.q.a,A=quiz.items.filter(x=>x.pick!=null),ok=A.filter(G).length;
 app.innerHTML=`<div class="qhead"><div class="qtop"><button id="quit">Terminar</button><span>${quiz.i+1} de ${n}: <span style="color:var(--ok)">${ok} bien</span>, <span style="color:var(--ko)">${A.length-ok} mal</span></span></div>
 <div class="track"><i style="width:${(quiz.i+(ans?1:0))*100/n}%"></i></div></div>
 <p class="qtheme">${esc(qname(q))}${q.src?'. '+esc(q.src):''}${old1(q)}</p>${caso(q)}<p class="qtext">${mq(q,q.q)}</p>
 <div class="opts">${it.ord.map((oi,k)=>{const c=!ans?'':oi===q.a?'ok':k===it.pick?'ko':'dim';return `<button class="opt ${c}" data-k="${k}" ${ans?'disabled':''}><span class="bub">${'ABCD'[k]}</span><span>${mq(q,q.o[oi])}</span></button>`}).join('')}</div>
 ${ans?`<div class="fb ${G(it)?'ok':'ko'}" role="status"><strong>${G(it)?'Correcta':'Incorrecta. La buena es la '+'ABCD'[it.ord.indexOf(q.a)]}</strong>${q.e?mq(q,q.e):isOf(q)?(op==='a1'?'Respuesta según las soluciones del examen.':'Es la respuesta de la plantilla oficial del INAP.')+(q.tp?` La materia está en el tema ${q.tp}, «${esc(tema(String(q.tp)).short)}».`:''):'Esta pregunta la importaste tú y aún no tiene explicación.'}</div><div class="next"><button class="btn" id="nextq">${quiz.i+1<n?'Siguiente':'Ver resultado'}</button></div>`:''}`;
 if(ans)$('nextq').focus({preventScroll:true})}
const clock=()=>{const s=Math.max(0,Math.round((quiz.end-Date.now())/1e3));return `${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`};
function renderExam(){const it=quiz.items[quiz.i],q=it.q,n=quiz.items.length,P=quiz.parts||OPS[op].ex.parts,c=quiz.items.filter(x=>x.pick!=null).length,op1=$('hoja')&&$('hoja').open;
 app.innerHTML=`<div class="qhead"><div class="qtop"><button id="endx">Entregar</button><span>${quiz.i+1} de ${n}, <b id="clk" style="color:var(--ink)">${clock()}</b></span></div><div class="track"><i style="width:${c*100/n}%"></i></div></div>
 <div id="ask"></div><p class="qtheme">${esc(P[it.p].n)}${quiz.parts&&quiz.items.length?old1(q):''}</p>${caso(q)}<p class="qtext">${mq(q,q.q)}</p>
 <div class="opts">${it.ord.map((oi,k)=>`<button class="opt ${k===it.pick?'sel':''}" data-k="${k}" aria-pressed="${k===it.pick}"><span class="bub">${'ABCD'[k]}</span><span>${mq(q,q.o[oi])}</span></button>`).join('')}</div>
 <div class="next"><button class="btn alt" id="prevx" ${quiz.i?'':'disabled'}>Anterior</button><button class="btn" id="nextx">${quiz.i+1<n?(it.pick==null?'Dejar en blanco':'Siguiente'):'Entregar'}</button></div>
 <details class="hoja" id="hoja" ${op1?'open':''}><summary>Hoja de respuestas: ${c} de ${n} contestadas</summary>${P.map((p,pi)=>!quiz.items.some(x=>x.p===pi)?'':`<p class="note">${esc(p.n)}</p><div class="cells">${quiz.items.map((x,i)=>x.p===pi?`<button data-j="${i}" class="${x.pick!=null?'on':''}" ${i===quiz.i?'aria-current="true"':''} aria-label="Pregunta ${i+1}, ${x.pick!=null?'contestada':'en blanco'}">${i+1}</button>`:'').join('')}</div>`).join('')}</details>`;
 tick=setInterval(()=>{if(!quiz||!quiz.exam||quiz.done)return clearInterval(tick);if(Date.now()>=quiz.end){clearInterval(tick);return finish()}const e=$('clk');if(e)e.textContent=clock()},1000)}
function ask(){const b=quiz.items.filter(x=>x.pick==null).length;$('ask').innerHTML=`<div class="empty" style="margin-bottom:18px" role="alertdialog" aria-label="Entregar el examen"><p>${b?`Tienes ${pl(b,'pregunta','preguntas')} en blanco. `:''}Al entregar se corrige y ya no puedes cambiar respuestas.</p><button class="btn" id="okx">Entregar el examen</button> <button class="btn alt" id="nox">Seguir</button></div>`;scrollTo(0,0);$('okx').focus()}
function score(q,good){const s=st.stat[q.id]||(st.stat[q.id]={ok:0,ko:0});good?s.ok++:s.ko++;if(!good)st.err[q.id]=1}
function pick(k){const it=quiz.items[quiz.i];
 if(quiz.exam){it.pick=it.pick===k?null:k;keep();const y=scrollY;render();return scrollTo(0,y)}
 if(it.pick!=null)return;it.pick=k;const good=it.ord[k]===it.q.a;
 if(!noSc(it.q)){score(it.q,good);if(good&&quiz.kind==='err')delete st.err[it.q.id];save()}render()}
const fx=n=>n.toFixed(1).replace('.',',');
function renderResult(){const I=quiz.items,n=I.length,G=x=>x.pick!=null&&x.ord[x.pick]===x.q.a,ok=I.filter(G).length,bl=I.filter(x=>x.pick==null).length,ko=n-ok-bl,net=(o,k)=>Math.max(0,o-k/(quiz.pen||3));
 const P=quiz.exam?quiz.parts||OPS[op].ex.parts:[];
 app.innerHTML=`<p class="qtheme">${esc(quiz.title)}</p>${quiz.late?'<p class="note">El tiempo se acabó antes de que lo entregaras. Se ha corregido con lo que tenías contestado.</p>':''}<div class="slab"><div class="big">${fx(net(ok,ko)*10/n)}</div><div><b>${pl(ok,'acierto','aciertos')}, ${pl(ko,'fallo','fallos')}${bl?`, ${bl} en blanco`:''}</b><p>Nota sobre 10 con la penalización del examen: cada fallo resta un ${quiz.pen===4?'cuarto':'tercio'} de acierto.${quiz.kind==='err'?` Quedan ${errCount()} por repasar.`:''}</p></div></div>
 ${P.some((p,i)=>I.some(y=>y.p===i))?`<table class="parts"><thead><tr><th scope="col">Parte</th><th scope="col">Bien</th><th scope="col">Mal</th><th scope="col">Neto</th></tr></thead><tbody>${P.map((p,i)=>{const x=I.filter(y=>y.p===i);if(!x.length)return '';const o=x.filter(G).length,k=x.filter(y=>y.pick!=null&&!G(y)).length;return `<tr><td>${esc(p.n)}</td><td>${o}</td><td>${k}</td><td>${fx(net(o,k))} de ${x.length}</td></tr>`}).join('')}</tbody></table><p class="note">La nota oficial la calcula el tribunal con su propia fórmula y su corte. Usa esta para comparar tus simulacros.</p>`:''}
 <div class="bar">${quiz.exam?'':'<button class="btn" id="again">Repetir</button>'}<button class="btn ${quiz.exam?'':'alt'}" id="back">Volver</button></div>
 <h2>Revisión</h2><div class="rev">${I.map(x=>{const g=G(x);return `<details class="${g?'ok':x.pick==null?'bl':''}"><summary>${mq(x.q,x.q.q)}</summary><p>${g?'Acertada':x.pick==null?'En blanco':'Marcaste: '+mq(x.q,x.q.o[x.ord[x.pick]])}.<br>Correcta: ${mq(x.q,x.q.o[x.q.a])}${x.q.e?'<br>'+mq(x.q,x.q.e):''}</p></details>`}).join('')}</div>`}

/*IMPORTAR*/

/* ---- eventos ---- */
document.querySelector('.ops').addEventListener('click',e=>{const b=e.target.closest('[data-op]');if(b)setOp(b.dataset.op)});
$('nav').addEventListener('click',e=>{const b=e.target.closest('button[data-v]');if(b)setView(b.dataset.v)});
app.addEventListener('input',e=>{const d=e.target.dataset||{};if(cs!=null&&(d.ca!=null||d.cr!=null)){const v=cGet(cs);if(d.ca!=null)v.a[+d.ca]=e.target.value;else{v.r[+d.cr]=+e.target.value}cSet(cs,v);if(d.cr!=null)renderCase.tot();return}if(e.target.id==='find'){filt=e.target.value;$('tl').innerHTML=groupList(filt)}});
app.addEventListener('change',e=>{if(e.target.id==='bkfile'&&e.target.files[0]){bkRead(e.target.files[0]);e.target.value=''}});
app.addEventListener('click',e=>{const C=s=>e.target.closest(s);let b;
 if(b=C('[data-th]')){view='teoria';quiz=null;tmSel=null;thTopic=b.dataset.th;return go()}
 if(b=C('[data-tm]')){view='temas';quiz=null;thTopic=null;tmSel=b.dataset.tm;return go()}
 if(b=C('[data-go]'))return setView(b.dataset.go);
 if(b=C('[data-rd]')){const k=rk(b.dataset.rd);if(st.rd[k])delete st.rd[k];else st.rd[k]=1;save();b.textContent=st.rd[k]?'Quitar de estudiados':'Marcar como estudiado';b.setAttribute('aria-pressed',!!st.rd[k]);return}
 if(b=C('[data-say]'))return speak(b);
 if(b=C('[data-case]')){cs=+b.dataset.case;return go()}
 if(b=C('[data-start]'))return start(b.dataset.start,b);
 if(b=C('[data-ofx]')){exSel=+b.dataset.ofx;return go()}
 if(b=C('[data-ofgo]'))return startOf(b.dataset.ofgo);
 if(b=C('[data-ofpr]'))return pracOf1(b.dataset.ofpr);
 if(b=C('[data-exam]'))return startExam(+b.dataset.exam,b.dataset.b);
 if(b=C('[data-psi]')){const k=b.dataset.psi;quiz={kind:'psi',psi:k,title:k==='mix'?'Psicotécnicos':PSI[k].n,items:psico(k,20).map(item),i:0,done:false};return go()}
 if(b=C('[data-size]')){size=+b.dataset.size;return render()}
 if(b=C('[data-j]')){quiz.i=+b.dataset.j;return go()}
 if((b=C('.opt'))&&!b.disabled)return pick(+b.dataset.k);
 const id=e.target.id;
 if(id==='bkout')bkOut();
 else if(id==='bkpick')$('bkfile').click();
 else if(id==='bkyes')bkPut();
 else if(id==='bkno'){bkIn=null;$('bkmsg').innerHTML=''}
 else if(id==='nextq'){if(quiz.i+1<quiz.items.length)quiz.i++;else quiz.done=true;go()}
 else if(id==='nextx'){if(quiz.i+1<quiz.items.length){quiz.i++;keep();go()}else ask()}
 else if(id==='prevx'){quiz.i--;go()}
 else if(id==='endx')ask();
 else if(id==='okx')finish();
 else if(id==='nox')$('ask').innerHTML='';
 else if(id==='latex')finishLate();
 else if(id==='resume'){quiz=saved.quiz;go()}
 else if(id==='quit'){if(quiz.items.some(x=>x.pick!=null)){quiz.items=quiz.items.filter(x=>x.pick!=null);quiz.done=true}else quiz=null;go()}
 else if(id==='csback'){cs=null;go()}
 else if(id==='exback'){exSel=null;go()}
 else if(id==='csgo'){const v=cGet(cs);v.end=Date.now()+cMin(NX.se[cs])*6e4;cSet(cs,v);renderCase()}
 else if(id==='back'){quiz=null;go()}
 else if(id==='tmback'){tmSel=null;go()}
 else if(id==='thback'){thTopic=null;go()}
 else if(id==='again'){const k=quiz.kind,o=quiz;let qs=o.items.map(x=>x.q);
  if(k==='err'){qs=qs.filter(q=>st.err[q.id]);if(!qs.length)return setView('errores')}
  if(k==='psi')qs=psico(o.psi,20);
  quiz={kind:k,psi:o.psi,title:o.title,items:(k==='ofx'||k==='err'?qs:shuf(qs)).map(k==='ofx'?q=>({...item(q),ord:[0,1,2,3]}):item),i:0,done:false};go()}
/*IMPEV*/
document.addEventListener('keydown',e=>{if(!quiz||quiz.done||e.ctrlKey||e.metaKey||e.altKey||/TEXTAREA|SELECT|INPUT/.test(e.target.tagName))return;
 const k='abcd1234'.indexOf(e.key.toLowerCase()),it=quiz.items[quiz.i];
 if(k>=0&&(quiz.exam||it.pick==null))pick(k%4);
 else if(quiz.exam&&e.key==='ArrowRight'&&quiz.i+1<quiz.items.length){quiz.i++;go()}
 else if(quiz.exam&&e.key==='ArrowLeft'&&quiz.i){quiz.i--;go()}
 else if(e.key==='Enter'&&!quiz.exam&&it.pick!=null){const b=$('nextq');if(b&&document.activeElement!==b)b.click()}});
const J=u=>fetch(u,{cache:'no-cache'}).then(r=>{if(!r.ok)throw 0;return r.json()});
Promise.all([J('questions.json?v=20261229ae'),J('ampliacion.json?v=20261229ae'),J('oficiales.json?v=20261229ae').catch(()=>({q:[],cx:[],ex:[]}))]).then(([d,x,o])=>{DB=d;NX=x;OF=o;OF.m=new Map(o.q.map(q=>[q.id,q]));
 let ch=0;for(const q of st.imp)if(q.t===99){const o=OVR[qh(q.q)];if(o){q.t=o;ch++}}if(ch)save();
 dedupe();fillExp();for(const q of DB.questions){if(q.of&&(q.t<8?OLDN:OLDT).test(q.q))q.old=1;if(q.id==='xmx7vjqthszyn68')q.t=22;if(q.id==='xmx7vjqqsc0e25'||q.of&&/1553\/2005/.test(q.q))q.old=1}DB.topics.push({id:99,b:0,n:'Sin tema asignado'});a2Exams();build();if(late())finishLate();else render();
}).catch(e=>{console.error(e);app.innerHTML='<div class="empty"><p>No se pudieron cargar las preguntas. Comprueba la conexión y recarga la página.</p></div>'});
