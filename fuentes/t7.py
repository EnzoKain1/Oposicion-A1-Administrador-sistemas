from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});er=[]
    pg.on('pageerror',lambda e:er.append(str(e)));pg.on('response',lambda r:er.append(r.url) if r.status==404 else 0)
    pg.goto('http://localhost:8123/test.html');pg.wait_for_selector('[data-op]');pg.wait_for_timeout(1500)
    print(pg.evaluate('''()=>window.__ev(`(()=>{const R={};let ov=[];const W=()=>document.documentElement.scrollWidth;
     OF.ex.forEach((e,i)=>{op=e.op;view='simulacro';quiz=null;cs=null;exSel=i;chrome();renderEx();if(W()>391)ov.push(['ex',i]);
      for(const btn of [...document.querySelectorAll('[data-ofgo]')].map(x=>x.dataset.ofgo)){startOf(btn);if(quiz.items.some(x=>!x.q||x.q.o.length!==4))ov.push(['q',i]);quiz.items.forEach((x,k)=>{quiz.i=k;clearInterval(tick);renderExam();clearInterval(tick);if(W()>391)ov.push([e.n,x.q.id,W()]);x.pick=x.q.a});const n=quiz.items.length;finish();const t=document.querySelector('.big').textContent;(R[e.op]=R[e.op]||[]).push(e.n+' '+btn+': '+n+' → '+t);if(W()>391)ov.push(['res',i,W()])}
      for(const btn of [...document.querySelectorAll('[data-ofpr]')].map(x=>x.dataset.ofpr)){pracOf1(btn);quiz.i=0;renderQuiz();pick(0);quiz=null}
     });return JSON.stringify([R,ov.slice(0,20),ov.length])})()`)'''))
    print(er[:5])
    pg.evaluate("window.__ev(`st.stat={};st.err={};op='c1';view='simulacro';quiz=null;exSel=null;go()`)");pg.wait_for_timeout(300);pg.screenshot(path='s_of1.png',full_page=True)
    pg.evaluate("window.__ev(`exSel=0;go()`)");pg.wait_for_timeout(200);pg.screenshot(path='s_of2.png',full_page=True)
    pg.evaluate("window.__ev(`startOf('0,1');quiz.i=80;go()`)");pg.wait_for_timeout(600);pg.screenshot(path='s_of3.png',full_page=True)
    pg.evaluate("window.__ev(`quiz=null;op='c2';view='psico';go()`)");pg.wait_for_timeout(200);pg.screenshot(path='s_of4.png',full_page=True)
    pg.evaluate("window.__ev(`exSel=11;quiz=null;op='c2';startOf('0,1');quiz.i=50;go()`)");pg.wait_for_timeout(600);pg.screenshot(path='s_of5.png',full_page=True)
    pg.evaluate("window.__ev(`quiz=null;op='a1';view='temas';tmSel='25';go()`)");pg.wait_for_timeout(200);pg.screenshot(path='s_of6.png',full_page=True);b.close()
