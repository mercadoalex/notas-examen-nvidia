#!/usr/bin/env python3
"""Lee las preguntas de ../preguntas/*.md y crea simulacro.html (un solo archivo).

Uso: python3 generar_simulacro.py
Luego abre simulacro.html en el navegador.
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
FILES = [("01-infraestructura.md", "INF"), ("02-conocimientos-de-ia.md", "IA"), ("03-operaciones.md", "OPS")]


def clean(text):
    return text.replace("`", "").replace("*", "").strip()


def parse(path, area):
    qs, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^### ((?:INF|IA|OPS)-\d+)\s*$", line)
        if m:
            if cur:
                qs.append(cur)
            cur = {"id": m.group(1), "area": area, "q": [], "opts": {}, "ans": None, "why": []}
            continue
        if (line.startswith("## ") or line.startswith("<!--")) and cur:
            qs.append(cur)
            cur = None
            continue
        if cur is None:
            continue
        mo = re.match(r"^- ([A-D])\) (.*)$", line)
        ma = re.match(r"^\*\*Respuesta: ([A-D])\.\*\*\s*(.*)$", line)
        if ma:
            cur["ans"] = ma.group(1)
            cur["why"].append(ma.group(2))
        elif cur["ans"] is not None:
            if line.strip():
                cur["why"].append(line.strip())
        elif mo:
            cur["opts"][mo.group(1)] = clean(mo.group(2))
        elif not re.match(r"^\|[-| ]+\|$", line):
            cur["q"].append(line.replace("|", " | ").strip() if line.startswith("|") else line)
    if cur:
        qs.append(cur)
    return qs


def build():
    allq = []
    for name, area in FILES:
        allq += parse(ROOT / "preguntas" / name, area)
    out = []
    for q in allq:
        assert sorted(q["opts"]) == ["A", "B", "C", "D"], q["id"]
        assert q["ans"] in q["opts"], q["id"]
        out.append({"id": q["id"], "area": q["area"], "q": clean("\n".join(q["q"])),
                    "opts": q["opts"], "ans": q["ans"], "why": clean(" ".join(q["why"]))})
    return out


TEMPLATE = r"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Simulacro NCA-AIIO</title>
<style>
:root{--bg:#f8fafc;--fg:#0f172a;--card:#fff;--line:#cbd5e1;--acc:#2563eb;--ok:#047857;--bad:#b91c1c;--mut:#475569}
@media(prefers-color-scheme:dark){:root{--bg:#0f172a;--fg:#f1f5f9;--card:#1e293b;--line:#475569;--acc:#60a5fa;--ok:#34d399;--bad:#f87171;--mut:#94a3b8}}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif}
#app{max-width:720px;margin:0 auto;padding:16px}
h1{font-size:24px}.muted{color:var(--mut);font-size:14px}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;font-weight:600}
.timer{font-variant-numeric:tabular-nums;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:2px 10px}
.timer.warn{color:var(--bad);border-color:var(--bad)}
.qtext{white-space:pre-wrap;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px;margin-bottom:10px}
.opt{display:block;width:100%;text-align:left;background:var(--card);color:var(--fg);border:2px solid var(--line);border-radius:10px;padding:10px 12px;margin:6px 0;font:inherit;cursor:pointer}
.opt.sel{border-color:var(--acc);background:rgba(37,99,235,.12)}
.nav{display:flex;gap:8px;margin:12px 0;flex-wrap:wrap}
.btn{background:var(--card);color:var(--fg);border:1px solid var(--line);border-radius:8px;padding:8px 14px;font:inherit;cursor:pointer}
.btn:disabled{opacity:.4;cursor:default}.btn.big{display:block;width:100%;margin:8px 0;padding:14px;font-weight:600}
.btn.danger{border-color:var(--bad);color:var(--bad);margin-top:12px}
.grid{display:flex;flex-wrap:wrap;gap:4px}
.cell{width:34px;height:30px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg);cursor:pointer;font-size:12px}
.cell.ans{background:rgba(37,99,235,.25)}.cell.flag{border:2px solid #f59e0b}.cell.cur{outline:2px solid var(--fg)}
.wrong{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px;margin:10px 0}
.good{color:var(--ok);font-weight:600}
</style></head><body><div id="app"></div>
<script>
const Q=__DATA__;
const AREA={INF:'Infraestructura',IA:'Conocimientos de IA',OPS:'Operaciones'};
const app=document.getElementById('app');
function el(t,c,x){const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e;}
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=a[i];a[i]=a[j];a[j]=t;}return a;}
let S=null,tick=null;
function fmt(s){s=Math.max(0,s);const m=Math.floor(s/60),r=s%60;return String(m).padStart(2,'0')+':'+String(r).padStart(2,'0');}
function home(){
  clearInterval(tick);app.innerHTML='';
  app.append(el('h1',null,'Simulacro NCA-AIIO'));
  app.append(el('p','muted','Banco de '+Q.length+' preguntas originales de práctica. Elige un modo.'));
  try{const h=JSON.parse(localStorage.getItem('nca_hist')||'[]');if(h.length){app.append(el('h2',null,'Intentos anteriores'));h.slice(-5).forEach(function(x){app.append(el('p','muted',x));});}}catch(e){}
  const full=Math.round(Q.length*1.2);
  const modes=[
    {t:'Examen: 50 preguntas, 60 min',n:50,min:60},
    {t:'Completo: '+Q.length+' preguntas, '+full+' min',n:0,min:full},
    {t:'Práctica: 50 preguntas, sin tiempo',n:50,min:0}];
  modes.forEach(function(m){const b=el('button','btn big',m.t);b.onclick=function(){start(m);};app.append(b);});
  app.append(el('p','muted','El modo examen toma 20 de infraestructura, 19 de IA y 11 de operaciones (pesos 40, 38 y 22). Confirma el número de preguntas y el tiempo del examen real en la página oficial.'));
}
function pick(n){
  if(!n)return shuffle(Q);
  const w={INF:0.40,IA:0.38,OPS:0.22};let out=[];
  for(const k in w){out=out.concat(shuffle(Q.filter(function(q){return q.area===k;})).slice(0,Math.round(n*w[k])));}
  return shuffle(out);
}
function start(m){
  S={qs:pick(m.n),ans:{},flag:{},i:0,end:m.min?Date.now()+m.min*60000:0,start:Date.now(),done:false};
  clearInterval(tick);
  if(S.end){tick=setInterval(function(){
    const left=Math.round((S.end-Date.now())/1000);
    const t=document.getElementById('timer');
    if(t){t.textContent=fmt(left);t.className=left<300?'timer warn':'timer';}
    if(left<=0)finish();
  },1000);}
  show();
}
function show(){
  app.innerHTML='';
  const q=S.qs[S.i];
  const top=el('div','top');
  top.append(el('span',null,'Pregunta '+(S.i+1)+' de '+S.qs.length+' · '+AREA[q.area]));
  const t=el('span','timer',S.end?fmt(Math.round((S.end-Date.now())/1000)):'Sin tiempo');t.id='timer';top.append(t);
  app.append(top);
  app.append(el('div','qtext',q.q));
  ['A','B','C','D'].forEach(function(L){
    const b=el('button','opt'+(S.ans[S.i]===L?' sel':''),L+') '+q.opts[L]);
    b.onclick=function(){S.ans[S.i]=L;show();};
    app.append(b);
  });
  const nav=el('div','nav');
  const prev=el('button','btn','Anterior');prev.disabled=S.i===0;prev.onclick=function(){S.i--;show();};
  const fl=el('button','btn',S.flag[S.i]?'Quitar marca':'Marcar para revisar');fl.onclick=function(){S.flag[S.i]=!S.flag[S.i];show();};
  const next=el('button','btn','Siguiente');next.disabled=S.i===S.qs.length-1;next.onclick=function(){S.i++;show();};
  nav.append(prev,fl,next);app.append(nav);
  const grid=el('div','grid');
  S.qs.forEach(function(_,k){
    const g=el('button','cell'+(S.ans[k]?' ans':'')+(S.flag[k]?' flag':'')+(k===S.i?' cur':''),String(k+1));
    g.onclick=function(){S.i=k;show();};grid.append(g);
  });
  app.append(grid);
  const fin=el('button','btn danger','Terminar y ver resultado');
  fin.onclick=function(){
    const un=S.qs.length-Object.keys(S.ans).length;
    if(un===0||confirm('Te faltan '+un+' sin responder. ¿Terminar?'))finish();
  };
  app.append(fin);
}
function finish(){
  if(S.done)return;S.done=true;clearInterval(tick);app.innerHTML='';
  let ok=0;const by={INF:[0,0],IA:[0,0],OPS:[0,0]};const wrong=[];
  S.qs.forEach(function(q,k){
    by[q.area][1]++;
    if(S.ans[k]===q.ans){ok++;by[q.area][0]++;}else wrong.push([q,S.ans[k]]);
  });
  const pct=Math.round(100*ok/S.qs.length);
  const mins=Math.round((Date.now()-S.start)/60000);
  app.append(el('h1',null,'Resultado: '+ok+' de '+S.qs.length+' ('+pct+'%)'));
  app.append(el('p','muted','Tiempo usado: '+mins+' min'));
  for(const k in by){const a=by[k][0],b=by[k][1];if(b)app.append(el('p',null,AREA[k]+': '+a+' de '+b+' ('+Math.round(100*a/b)+'%)'));}
  const ids=wrong.map(function(w){return w[0].id;}).join(', ');
  const sum='Simulacro NCA-AIIO '+new Date().toLocaleDateString('es-MX')+': '+ok+' de '+S.qs.length+' ('+pct+'%). '+Object.keys(by).filter(function(k){return by[k][1];}).map(function(k){return AREA[k]+' '+by[k][0]+'/'+by[k][1];}).join(', ')+'. Fallos: '+(ids||'ninguno')+'.';
  try{const h=JSON.parse(localStorage.getItem('nca_hist')||'[]');h.push(sum);localStorage.setItem('nca_hist',JSON.stringify(h));}catch(e){}
  app.append(el('h2',null,'Resumen para pegar en el chat'));
  const ta=el('textarea');ta.readOnly=true;ta.value=sum;ta.rows=4;ta.style.width='100%';app.append(ta);
  if(wrong.length)app.append(el('h2',null,'Para repasar'));
  wrong.forEach(function(w){
    const q=w[0],mine=w[1];
    const box=el('div','wrong');
    box.append(el('div','muted',q.id+' · '+AREA[q.area]));
    box.append(el('div','qtext',q.q));
    box.append(el('div',null,'Tu respuesta: '+(mine?mine+') '+q.opts[mine]:'sin responder')));
    box.append(el('div','good','Correcta: '+q.ans+') '+q.opts[q.ans]));
    box.append(el('div','muted',q.why));
    app.append(box);
  });
  const again=el('button','btn big','Volver al inicio');again.onclick=home;app.append(again);
}
home();
</script></body></html>
"""


def main():
    data = build()
    counts = {}
    for q in data:
        counts[q["area"]] = counts.get(q["area"], 0) + 1
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    (HERE / "simulacro.html").write_text(TEMPLATE.replace("__DATA__", payload), encoding="utf-8")
    print("preguntas:", len(data), counts)


if __name__ == "__main__":
    main()
