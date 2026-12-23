# Run by build.py (exec) last, after hv_patch.py. Adds the Pointer section (SGPA calculator), the fourth section next to
# Attendance, Expenses and Assignments. Works on the globals `t` (page) and `CSS`. Stored on the device under "bw_pointer".
# The idea comes from "Pointer" by Dhruvin Bhuptani (https://djscepointer.github.io/). The code here is our own.

# ---- P1. wiring: section id "pointer", tab ids start with "pt-" ----
t = rep(t, "home:[['home','Home']],last:{}};", "home:[['home','Home']],pointer:[['pt-marks','Marks'],['pt-goal','Target']],last:{}};", label='pt nav')
t = rep(t, "t.startsWith('as-')?'assignments':t==='home'?'home':'attendance'}", "t.startsWith('as-')?'assignments':t.startsWith('pt-')?'pointer':t==='home'?'home':'attendance'}", label='pt secOf')
t = rep(t, "$('#view-home').hidden=t!=='home';", "$('#view-home').hidden=t!=='home';$('#view-pointer').hidden=!String(t).startsWith('pt-');", label='pt setTab')
t = rep(t, "if(typeof renderAssignments==='function')renderAssignments()}else renderAnalytics();",
        "if(typeof renderAssignments==='function')renderAssignments()}else if(String(ui.tab).startsWith('pt-')){if(typeof renderPointer==='function')renderPointer()}else renderAnalytics();", label='pt render')
t = rep(t, "...NAV.expenses,...NAV.assignments].some(", "...NAV.expenses,...NAV.assignments,...NAV.pointer].some(", label='pt nav restore')
t = rep(t, "const NI={\n",
        "const NI={\n  'pt-marks':'<path d=\"M22 10 12 5 2 10l10 5 10-5z\"/><path d=\"M6 12v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5\"/><path d=\"M22 10v6\"/>',\n"
        "  'pt-goal':'<circle cx=\"12\" cy=\"12\" r=\"9\"/><circle cx=\"12\" cy=\"12\" r=\"5\"/><circle cx=\"12\" cy=\"12\" r=\"1\"/>',\n", label='pt icons')
t = rep(t, "'as-tasks':'assignments'},items=sec==='home'?", "'as-tasks':'assignments','pt-marks':'pointer'},items=sec==='home'?", label='pt bnav map')
t = rep(t, "['as-tasks','Assignments']]:NAV[sec];", "['as-tasks','Assignments'],['pt-marks','Pointer']]:NAV[sec];", label='pt bnav')

# ---- P2. section switch (computer and phone) and tab buttons for the computer tab bar ----
CAP = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5"/><path d="M22 10v6"/></svg>'
t = rep(t, 'Assignments</button></div>', 'Assignments</button><button type="button" data-act="switch-sec" data-sec="pointer" aria-pressed="false">' + CAP + 'Pointer</button></div>', count=2, label='pt switch')
PTAB = '<button id="tab-pt-%s" data-act="switch-tab" data-tab="pt-%s" role="tab" aria-controls="view-pointer" aria-selected="false" tabindex="-1" hidden="" class="tab relative h-11 px-4 text-sm motion-safe:transition-colors">%s<span class="bar absolute left-3 right-3 -bottom-px h-[2px] rounded-full bg-zinc-50"></span></button>'
t = rep(t, 'Summary<span class="bar absolute left-3 right-3 -bottom-px h-[2px] rounded-full bg-zinc-50"></span></button></nav>',
        'Summary<span class="bar absolute left-3 right-3 -bottom-px h-[2px] rounded-full bg-zinc-50"></span></button>' + PTAB % ('marks', 'marks', 'Marks') + PTAB % ('goal', 'goal', 'Target') + '</nav>', label='pt tabs')

# ---- P3. backups, restore, move-by-link and reset carry the marks too ----
t = rep(t, "assignments:JSON.parse(localStorage.getItem('bw_assignments')||'null')};", "assignments:JSON.parse(localStorage.getItem('bw_assignments')||'null'),pointer:JSON.parse(localStorage.getItem('bw_pointer')||'null')};", label='pt backup')
t = rep(t, "assignments:(typeof AS!=='undefined'?AS:null)});", "assignments:(typeof AS!=='undefined'?AS:null),pointer:(typeof PT!=='undefined'&&PT.dept?PT:undefined)});", label='pt link out')
t = rep(t, "if(as)localStorage.setItem('bw_assignments',JSON.stringify(as))}", "if(as)localStorage.setItem('bw_assignments',JSON.stringify(as))}if(o.pointer&&typeof applyPtIn==='function')applyPtIn(o.pointer);", label='pt restore file')
t = rep(t, "if(o.assignments)try{localStorage.setItem('bw_assignments',JSON.stringify(o.assignments))}catch(e){}",
        "if(o.assignments)try{localStorage.setItem('bw_assignments',JSON.stringify(o.assignments))}catch(e){}if(o.pointer&&typeof applyPtIn==='function')applyPtIn(o.pointer);", label='pt restore paste')
t = rep(t, "x:o.expenses,a:o.assignments}}", "x:o.expenses,a:o.assignments,p:o.pointer}}", label='pt link in')
t = rep(t, "if(incoming.a)try{localStorage.setItem('bw_assignments',JSON.stringify(incoming.a))}catch(e){}",
        "if(incoming.a)try{localStorage.setItem('bw_assignments',JSON.stringify(incoming.a))}catch(e){}if(incoming.p)try{localStorage.setItem('bw_pointer',JSON.stringify(incoming.p));if(typeof applyPtIn==='function')applyPtIn(incoming.p)}catch(e){}", label='pt link apply')
t = rep(t, "'ho_last_extra','bw_expenses','bw_assignments',", "'ho_last_extra','bw_expenses','bw_assignments','bw_pointer',", label='pt reset')

# ---- P4. a card on Home ----
t = rep(t, "return att+exp+asn;", "return att+exp+asn+(typeof ptHomeCard==='function'?ptHomeCard():'');", label='pt home card')
t = rep(t, "#view-assignments>*,#agrid>.grid-stack-item,", "#view-assignments>*,#view-pointer>*,#agrid>.grid-stack-item,", label='pt reveal')

# ---- P5. the section itself ----
MAIN = '''<main id="view-pointer" role="region" aria-label="Pointer" hidden class="relative max-w-6xl w-full mx-auto px-5 sm:px-6 py-8 flex flex-col gap-5">
    <div class="as-top"><div class="min-w-0"><p class="as-eyebrow">Unofficial SGPA calculator</p><h2>Pointer</h2></div><button type="button" class="btn btn-secondary pt-dept" data-act="pt-pick" id="pt-dept" hidden></button></div>
    <div id="pt-start"></div>
    <div id="pt-main" class="flex flex-col gap-5" hidden>
      <div class="pt-sem" role="group" aria-label="Semester"><button type="button" data-act="pt-sem" data-s="1">Semester I</button><button type="button" data-act="pt-sem" data-s="2">Semester II</button></div>
      <div id="pt-kpis" class="pt-kpis"></div>
      <div id="pt-pane-marks" class="flex flex-col gap-5">
        <p id="pt-note" class="pt-note" hidden></p>
        <div id="pt-list" class="pt-list"></div>
        <details id="pt-add" class="pt-card pt-add"><summary>+ Add a subject</summary>
          <div class="pt-form">
            <label class="pt-wide">Subject name<input id="pt-n" class="field" maxlength="60" autocomplete="off"></label>
            <label class="pt-wide">Credits<input id="pt-c" class="field num" type="number" inputmode="decimal" min="0.5" max="20" step="0.5" value="3"></label>
            <label>Internal marks, out of<input id="pt-i" class="field num" type="number" inputmode="numeric" min="0" max="500" value="40"></label>
            <label>End sem marks, out of<input id="pt-e" class="field num" type="number" inputmode="numeric" min="0" max="500" value="60"></label>
          </div>
          <button type="button" class="btn btn-primary" data-act="pt-add">Add subject</button></details>
        <div><button type="button" class="btn btn-secondary btn-sm" data-act="pt-clear">Clear this semester</button></div>
      </div>
      <div id="pt-pane-goal" class="flex flex-col gap-5" hidden>
        <section class="pt-card"><h3 class="pt-h">What SGPA do you want?</h3><div id="pt-goals" class="pt-goals" role="group" aria-label="Target SGPA"></div><p id="pt-verdict" class="pt-verdict" aria-live="polite"></p></section>
        <div id="pt-plan" class="pt-list"></div>
      </div>
      <details class="pt-card pt-rules"><summary>How this is worked out</summary>
        <ul><li><b>Grades:</b> O from 90%, A+ from 80%, A from 70%, B+ from 60%, B from 55%, C from 50%, P from 40%. They count as 10, 9, 8, 7, 6, 5 and 4 points.</li>
        <li><b>Passing:</b> internals, end sem, term work and practical each need 40% on their own. Miss one and that subject counts as F, 0 points.</li>
        <li><b>SGPA:</b> each subject's points times its credits, added up, then divided by all the credits.</li>
        <li><b>Expected:</b> assumes the marks still to come go as well as the ones you have entered.</li></ul></details>
    </div>
    <p class="pt-credit">Not an official DJSCE page. The subjects, credits and marks are for first year and may differ from yours, so check them against your own grade card. Your marks stay on this device. Idea from <a href="https://djscepointer.github.io/" target="_blank" rel="noopener noreferrer">Pointer by Dhruvin Bhuptani</a>.</p>
  </main>
  '''
t = rep(t, '<nav id="bnav" aria-label="Primary" class="m-only">', MAIN + '<nav id="bnav" aria-label="Primary" class="m-only">', label='pt main')

# ---- P6. data, sums and actions ----
SCRIPT = r'''<script>
/* ===== Bunk Wise · Pointer (SGPA calculator) =====
   Stored on this device under localStorage "bw_pointer":
   {v:1, dept, sem:1|2, goal, sets:{ 'comp-1':{ m:{rowId:{partId:number}}, x:[own subjects], h:[hidden row ids] } }}
*/
const PTK='bw_pointer';
/* one exam pattern = list of [part id, name, out of, head]; every head must reach 40% on its own */
const PT_PAT={
  theory:[['t1','Term Test 1',15,'in'],['t2','Term Test 2',15,'in'],['sl','Self-learning',10,'in'],['es','End sem',60,'es']],
  short:[['t1','Term Test 1',15,'in'],['t2','Term Test 2',15,'in'],['sl','Self-learning',10,'in']],
  w25:[['tw','Term work',25,'tw']],w40:[['tw','Term work',40,'tw']],w50:[['tw','Term work',50,'tw']],
  prac:[['tw','Term work',25,'tw'],['pr','Practical exam',25,'pr']]
};
const PT_HEAD={in:'internals',es:'end sem',tw:'term work',pr:'practical'};
/* course: [name, [suffix, credits, pattern], ...]. The grade card lists theory and lab as separate lines. */
const PT_LAB=n=>[n,['Theory',2,'theory'],['Lab',1,'w25']],PT_TUT=(n,c)=>[n,['Theory',c,'theory'],['Tutorial',1,'w25']],PT_ONE=(n,c,p)=>[n,['',c,p]];
const PT_C={
  ma1:PT_TUT('Engineering Mathematics I',3),ma2:PT_TUT('Engineering Mathematics II',3),
  bio:PT_ONE('Biology for Computing',3,'theory'),che:PT_LAB('Engineering Chemistry'),
  qph:PT_LAB('Quantum Physics'),phy:PT_LAB('Physics'),eph:PT_LAB('Engineering Physics'),
  spc:['Structured Programming (C)',['Theory',2,'theory'],['Lab',1,'prac']],jav:['Java (OOP)',['Theory',2,'theory'],['Lab',1,'prac']],
  egr:PT_LAB('Engineering Graphics'),eg1:['Engineering Graphics I',['Theory',1,'theory'],['Lab',1,'w25']],
  bee:PT_TUT('Basic Electrical & Digital Electronics',2),mec:PT_LAB('Engineering Mechanics'),amr:PT_LAB('Applied Mechanics & Robotics'),
  com:['Engineering Communication',['Theory',1,'short'],['Lab',1,'w50']],
  iil:PT_ONE('Ideation & Innovation Lab',1,'w25'),hwl:PT_ONE('Health & Wellness',2,'w50'),iks:PT_ONE('Indian Knowledge System',2,'w50')
};
const PT_G1='ma1 % spc egr bee iil hwl ai',PT_G2='ma2 % jav mec com iil iks hwl ai',PT_H1='ma1 qph spc amr com iil iks hwl ai',PT_H2='ma2 % jav egr bee iil hwl ai';
const ptMix=(s,x)=>s.replace('%',x);
/* department: [short name, full name, name of its AI course, sem I, sem II] */
const PT_D={
  comp:['COMPS','Computer Engineering','Foundations of AI',ptMix(PT_G1,'bio'),ptMix(PT_G2,'qph')],
  it:['IT','Information Technology','Fundamentals of AI',ptMix(PT_G1,'bio'),ptMix(PT_G2,'qph')],
  extc:['EXTC','Electronics & Telecommunication','AI Foundations',ptMix(PT_G1,'che'),ptMix(PT_G2,'phy')],
  mech:['MECH','Mechanical Engineering','Introduction to AI for Mechanical Engineers','ma1 eph spc mec com eg1 iil iks ai',ptMix(PT_H2,'che')],
  ds:['CSE-DS','CSE (Data Science)','Fundamentals of AI',PT_H1,ptMix(PT_H2,'bio')],
  iot:['IoT','CSE (IoT, Cyber Security & Blockchain)','AI-Assisted Software Development',PT_H1,ptMix(PT_H2,'bio')],
  aids:['AI-DS','AI & Data Science','Version Control Fundamentals',PT_H1,ptMix(PT_H2,'bio')],
  aiml:['AI-ML','AI & Machine Learning','AI Essentials for Freshers',PT_H1,ptMix(PT_H2,'bio')],
  own:['My list','My own list of subjects','','','']
};
const PT_GR=[['O',10,90],['A+',9,80],['A',8,70],['B+',7,60],['B',6,55],['C',5,50],['P',4,40]],PT_F=['F',0,0];
const PT_GOALS=[6,7,7.5,8,8.5,9,9.5,10];

/* ---------- saved data ---------- */
const ptNum=(v,lo,hi)=>typeof v==='number'&&isFinite(v)&&v>=lo&&v<=hi;
const ptHas=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
function ptClean(o){
  if(!o||typeof o!=='object')return null;
  const r={v:1,dept:ptHas(PT_D,o.dept)?o.dept:'',sem:o.sem===2?2:1,goal:PT_GOALS.includes(o.goal)?o.goal:8,sets:{}};
  for(const k of Object.keys(o.sets||{})){
    const m=/^([a-z]+)-([12])$/.exec(k),s=o.sets[k];if(!m||!ptHas(PT_D,m[1])||!s||typeof s!=='object')continue;
    const x=(Array.isArray(s.x)?s.x:[]).filter(a=>a&&/^u\d+$/.test(a.id)&&typeof a.n==='string'&&a.n.trim()&&ptNum(a.c,.5,20)&&a.c*2%1===0&&ptNum(a.i,0,500)&&ptNum(a.e,0,500)&&a.i+a.e>0).slice(0,30).map(a=>({id:a.id,n:a.n.trim().slice(0,60),c:a.c,i:a.i,e:a.e}));
    const set={m:{},x,h:(Array.isArray(s.h)?s.h:[]).filter(a=>typeof a==='string').slice(0,60)};
    ptRowsFor(m[1],+m[2],{x,h:[]}).forEach(w=>{const a=(s.m||{})[w.id];if(!a||typeof a!=='object')return;const b={};w.parts.forEach(p=>{if(ptNum(a[p[0]],0,p[2]))b[p[0]]=a[p[0]]});if(Object.keys(b).length)set.m[w.id]=b});
    r.sets[k]=set;
  }
  return r;
}
function ptRowsFor(dept,sem,set){
  const D=PT_D[dept];if(!D)return[];const out=[];
  D[2+sem].split(' ').filter(Boolean).forEach(id=>{
    const c=id==='ai'?PT_ONE(D[2],1,'w40'):PT_C[id];
    c.slice(1).forEach((l,i)=>out.push({id:id+i,name:c[0],kind:l[0],cr:l[1],parts:PT_PAT[l[2]]}));
  });
  set.x.forEach(a=>out.push({id:a.id,name:a.n,kind:'',cr:a.c,parts:[a.i?['in','Internal',a.i,'in']:null,a.e?['es','End sem',a.e,'es']:null].filter(Boolean)}));
  return out.filter(w=>!set.h.includes(w.id));
}
function ptLoad(){try{const o=ptClean(JSON.parse(localStorage.getItem(PTK)||'null'));if(o)return o}catch(e){}return ptClean({})}
let PT=ptLoad();
function ptSave(){try{localStorage.setItem(PTK,JSON.stringify(PT))}catch(e){toast('Could not save your marks',{type:'danger'})}}
function applyPtIn(x){const c=ptClean(x);if(!c)return;PT=c;ptSave()}
function ptSet(){const k=PT.dept+'-'+PT.sem;return PT.sets[k]||(PT.sets[k]={m:{},x:[],h:[]})}
const ptRows=()=>ptRowsFor(PT.dept,PT.sem,ptSet());
const ptUi={open:new Set()};

/* ---------- sums ---------- */
const PT_E=1e-9;
/* where one subject stands: marks got, marks still open, and the fewest extra marks that clear every head */
function ptStat(w,m){
  let got=0,seen=0,all=0;const H={};
  w.parts.forEach(([id,,max,h])=>{const v=m[id],on=v!==undefined,g=H[h]||(H[h]={got:0,max:0,left:0});all+=max;g.max+=max;if(on){got+=v;seen+=max;g.got+=v}else g.left+=max});
  let floor=0;const lost=[];
  Object.keys(H).forEach(h=>{const g=H[h],want=Math.max(0,Math.ceil(g.max*.4-g.got-PT_E));if(want>g.left+PT_E)lost.push(h);else floor+=want});
  return{got,seen,all,left:all-seen,floor,lost,H};
}
const ptGrade=p=>PT_GR.find(g=>p>=g[2]-PT_E)||PT_F;
/* fewest extra marks for at least this percentage, or null when it is out of reach */
function ptNeed(s,pct){if(s.lost.length)return null;const n=Math.max(s.floor,Math.ceil(s.all*pct/100-s.got-PT_E),0);return n>s.left+PT_E?null:n}
/* the grade if the marks still open are scored at this rate (0 to 1) */
function ptAt(s,rate){
  if(s.lost.length||Object.values(s.H).some(h=>h.got+h.left*rate<h.max*.4-PT_E))return PT_F;
  return ptGrade((s.got+s.left*rate)/s.all*100);
}
function ptSgpa(rows,grades){let c=0,p=0;rows.forEach((w,i)=>{c+=w.cr;p+=w.cr*grades[i][1]});return c?p/c:0}
function ptSummary(){
  const rows=ptRows(),M=ptSet().m,st=rows.map(w=>ptStat(w,M[w.id]||{})),seen=st.reduce((a,s)=>a+s.seen,0),got=st.reduce((a,s)=>a+s.got,0),avg=seen?got/seen:0;
  const on=rows.filter((w,i)=>st[i].seen),rate=s=>s.seen?s.got/s.seen:avg,at=d=>ptSgpa(rows,st.map(s=>ptAt(s,Math.min(1,Math.max(0,rate(s)+d)))));
  return{rows,st,any:seen>0,rate,exp:at(0),low:at(-.08),high:at(.08),max:ptSgpa(rows,st.map(s=>ptAt(s,1))),
    now:ptSgpa(on,st.filter(s=>s.seen).map(s=>s.lost.length?PT_F:ptGrade(s.got/s.seen*100))),n:on.length};
}
/* Best plan for a target: tries every mix of grades (dynamic programming over credit points) and keeps the one that
   shares the work out most evenly. A big ask in one subject costs more than small asks in several. */
function ptPlan(rows,st,goal){
  const opts=st.map(s=>{const o=[];PT_GR.slice().reverse().forEach(g=>{const n=ptNeed(s,g[2]);if(n===null)return;const x={g,n,cost:n?n*n/s.left:0};if(o.length&&o[o.length-1].n===n)o[o.length-1]=x;else o.push(x)});return o.length?o:[{g:PT_F,n:null,cost:0}]});
  let best=new Map([[0,{cost:0,prev:null,pick:null}]]);const layers=[best];
  rows.forEach((w,i)=>{const nx=new Map();best.forEach((b,p)=>opts[i].forEach(o=>{const q=Math.round(p+w.cr*2*o.g[1]),c=b.cost+o.cost,e=nx.get(q);if(!e||c<e.cost-PT_E)nx.set(q,{cost:c,prev:p,pick:o})}));best=nx;layers.push(nx)});
  const cr=rows.reduce((a,w)=>a+w.cr,0),want=goal*cr*2-1e-6;let end=null,top=0;
  best.forEach((b,p)=>{top=Math.max(top,p);if(p>=want&&(end===null||b.cost<best.get(end).cost-PT_E||(Math.abs(b.cost-best.get(end).cost)<=PT_E&&p>end)))end=p});
  const ok=end!==null;if(!ok)end=top;const picks=[];let p=end;
  for(let i=rows.length;i>0;i--){const e=layers[i].get(p);picks[i-1]=e.pick;p=e.prev}
  return{ok,sgpa:cr?end/2/cr:0,picks};
}

/* ---------- screen ---------- */
const ptFmt=n=>String(Math.round(n*100)/100);
const ptTone=g=>g[1]>=8?'good':g[1]>=4?'mid':'low';
const ptFull=w=>w.name+(w.kind?', '+w.kind.toLowerCase():'');
const ptTitle=w=>`<b>${esc(w.name)}</b>${w.kind?`<em>${w.kind}</em>`:''}`;
const ptDepts=()=>`<div class="pt-depts">${Object.keys(PT_D).map(k=>`<button type="button" data-act="pt-dept" data-k="${k}" aria-pressed="${PT.dept===k}"><b>${esc(PT_D[k][0])}</b><span>${esc(k==='own'?'Another college or year? Add your own subjects.':PT_D[k][1])}</span></button>`).join('')}</div>`;
function ptKpis(S){
  const f=n=>n.toFixed(2),c=(l,v,s)=>`<div class="pt-kpi"><span class="pt-kl">${l}</span><b class="num">${v}</b><span class="pt-ks">${s}</span></div>`;
  return`<div class="pt-kpi is-main"><span class="pt-kl">Expected SGPA</span><b class="num">${S.any?f(S.exp):'–'}</b><span class="pt-meter" aria-hidden="true"><i style="--p:${S.any?S.exp/10:0}"></i></span><span class="pt-ks">${S.any?'if you keep scoring the way you have so far':'enter marks in any subject to begin'}</span></div>`
    +c('So far',S.any?f(S.now):'–',S.any?`from ${S.n} of ${S.rows.length} grade lines`:'nothing entered')+c('Likely range',S.any?`${S.low.toFixed(1)}–${S.high.toFixed(1)}`:'–','a bit worse, a bit better')+c('Best possible',S.rows.length?f(S.max):'–','full marks from here on');
}
function ptCard(w){
  const m=ptSet().m[w.id]||{},id='pt-r-'+w.id;
  return`<details class="pt-card pt-row" data-r="${w.id}" ${ptUi.open.has(w.id)?'open':''}><summary><span class="pt-badge"></span><span class="pt-t">${ptTitle(w)}<small></small></span><svg class="pt-chev" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary>
<div class="pt-form">${w.parts.map(p=>`<label for="${id}-${p[0]}">${p[1]}, out of ${p[2]}<input id="${id}-${p[0]}" class="field num" type="number" inputmode="decimal" min="0" max="${p[2]}" step="0.5" autocomplete="off" data-pt="${p[0]}" value="${m[p[0]]??''}"></label>`).join('')}</div>
<p class="pt-err" role="alert" hidden></p><p class="pt-warn" hidden></p><div class="pt-lad"></div><button type="button" class="pt-rm" data-act="pt-rm" data-r="${w.id}">Remove subject</button></details>`;
}
/* updates numbers in place, so typing never loses focus */
function ptRefresh(){
  const S=ptSummary(),M=ptSet().m;$('#pt-kpis').innerHTML=ptKpis(S);
  S.rows.forEach((w,i)=>{
    const el=document.querySelector(`#pt-list [data-r="${w.id}"]`);if(!el)return;const s=S.st[i],g=ptAt(s,S.rate(s)),b=el.querySelector('.pt-badge');
    b.textContent=s.seen?g[0]:'–';b.className='pt-badge'+(s.seen?' is-'+ptTone(g):'');
    el.querySelector('small').textContent=`${w.cr} credit${w.cr===1?'':'s'} · `+(s.seen?`${ptFmt(s.got)}/${ptFmt(s.seen)} so far`+(s.left?` · ${ptFmt(s.left)} left`:' · complete'):`${ptFmt(s.all)} marks`);
    const wn=el.querySelector('.pt-warn');wn.hidden=!s.lost.length;wn.textContent=s.lost.length?`Below 40% in ${s.lost.map(h=>PT_HEAD[h]).join(' and ')}, so this subject counts as F. Ask your department how to clear it.`:'';
    const open=w.parts.filter(p=>(M[w.id]||{})[p[0]]===undefined);
    el.querySelector('.pt-lad').innerHTML=s.lost.length?'':!s.left?`<p class="pt-ll">All marks are in. Final grade: <b>${g[0]}</b>, ${ptFmt(s.got/s.all*100)}%.</p>`:`<p class="pt-ll">Marks you need from the ${ptFmt(s.left)} left${open.length===1?` in ${open[0][1].toLowerCase()}`:''}</p><div class="pt-lg">${PT_GR.map(x=>{const n=ptNeed(s,x[2]);return`<span class="${n===null?'is-no':n===0?'is-ok':''}"><b>${x[0]}</b><i class="num" aria-hidden="true">${n===null?'✕':n===0?'✓':n}</i><span class="sr-only">${n===null?'not possible':n===0?'secured':n+' marks'}</span></span>`}).join('')}</div>`;
  });
  return S;
}
function ptGoalPane(S){
  $('#pt-goals').innerHTML=PT_GOALS.map(g=>`<button type="button" data-act="pt-goal" data-g="${g}" aria-pressed="${g===PT.goal}">${g}</button>`).join('');
  const P=ptPlan(S.rows,S.st,PT.goal);
  $('#pt-verdict').textContent=!S.rows.length?'Add your subjects in Marks first.':P.ok?`${PT.goal} is possible. Here is one way to get ${P.sgpa.toFixed(2)}, with the least pressure on any one subject we could find.`:`${PT.goal} is out of reach now. The most you can get is ${P.sgpa.toFixed(2)}, and this is how.`;
  $('#pt-plan').innerHTML=S.rows.map((w,i)=>{const p=P.picks[i],s=S.st[i];return`<div class="pt-card pt-goal"><span class="pt-badge is-${ptTone(p.g)}">${p.g[0]}</span><span class="pt-t">${ptTitle(w)}<small>${p.n===null?(s.lost.length?`below 40% in ${s.lost.map(h=>PT_HEAD[h]).join(' and ')}`:'cannot be passed with the marks left'):!s.left?'all marks entered':p.n===0?'already secured':`get ${p.n} of the ${ptFmt(s.left)} marks left`}</small></span>${p.n&&s.left?`<span class="pt-pc num">${Math.round(p.n/s.left*100)}%</span>`:''}</div>`}).join('');
}
function renderPointer(){
  if(!$('#view-pointer'))return;const has=!!PT.dept,goal=ui.tab==='pt-goal',d=$('#pt-dept');
  $('#pt-main').hidden=!has;$('#pt-start').hidden=has;d.hidden=!has;
  if(!has){$('#pt-start').innerHTML=`<section class="pt-card"><h3 class="pt-h">Pick your department</h3><p class="pt-sub">First year at DJSCE. You can change this later, and your marks are kept for each one.</p>${ptDepts()}</section>`;return}
  d.textContent=PT_D[PT.dept][0];d.setAttribute('aria-label',`Department: ${PT_D[PT.dept][1]}. Change`);
  document.querySelectorAll('#view-pointer .pt-sem button').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.s===PT.sem)));
  $('#pt-pane-marks').hidden=goal;$('#pt-pane-goal').hidden=!goal;
  const rows=ptRows(),n=$('#pt-note');
  $('#pt-list').innerHTML=rows.length?rows.map(ptCard).join(''):'<p class="pt-sub">No subjects yet. Add your first one below.</p>';
  n.hidden=PT.sem!==2||PT.dept==='own';n.textContent='The Semester II list is a best guess, not official yet. Remove or add subjects to match your timetable.';
  if(!rows.length)$('#pt-add').open=true;
  const S=ptRefresh();if(goal)ptGoalPane(S);
}
function ptHomeCard(){
  const S=PT.dept?ptSummary():null,any=!!S&&S.any;
  return`<button type="button" class="hm-card" data-act="hm-go" data-to="pt-marks" aria-label="Open pointer"><span class="hm-ch"><span class="hm-ci">${hmSvg('pt-marks')}</span><span class="hm-ct">Pointer</span><span class="hm-go">${HM_ARROW}</span></span><span class="hm-big num">${any?S.exp.toFixed(2):'—'}</span><span class="hm-sub">${any?`Expected SGPA. Best possible ${S.max.toFixed(2)}`:'Enter your marks to see your SGPA.'}</span><span class="hm-meter" role="img" aria-label="${any?`Expected SGPA ${S.exp.toFixed(2)} out of 10`:'No marks entered'}"><i style="--p:${any?S.exp/10:0};--c:var(--ho-info)"></i></span><span class="hm-note">${any?`${esc(PT_D[PT.dept][0])}, semester ${PT.sem===1?'I':'II'}`:'SGPA calculator'}</span></button>`;
}
document.addEventListener('input',e=>{
  const p=e.target.dataset&&e.target.dataset.pt;if(!p)return;
  const el=e.target.closest('[data-r]'),r=el.dataset.r,max=+e.target.max,raw=e.target.value,bad=e.target.validity.badInput||(raw!==''&&!(+raw>=0&&+raw<=max)),M=ptSet().m;
  e.target.setAttribute('aria-invalid',String(bad));
  const er=el.querySelector('.pt-err');er.hidden=!bad;er.textContent=bad?`Enter a number from 0 to ${max}.`:'';
  if(raw!==''&&!bad)(M[r]=M[r]||{})[p]=+raw;else if(M[r]){delete M[r][p];if(!Object.keys(M[r]).length)delete M[r]}
  ptSave();ptRefresh();
});
document.addEventListener('toggle',e=>{const c=e.target;if(c.classList&&c.classList.contains('pt-row')&&c.isConnected)ptUi.open[c.open?'add':'delete'](c.dataset.r)},true);
Object.assign(A,{
  'pt-pick'(){$('#xmodal').innerHTML=`<div class="flex items-center mb-4"><h2 id="xmodal-title">Department</h2>${btn('×',{act:'as-close',icon:1,label:'Close',cls:'ml-auto'})}</div>${ptDepts()}`;Dlg.open($('#xmodal'))},
  'pt-dept'(e){PT.dept=e.dataset.k;ptUi.open.clear();$('#pt-add').open=false;ptSave();if(Dlg.cur)Dlg.close();renderPointer();window.scrollTo(0,0)},
  'pt-sem'(e){PT.sem=+e.dataset.s;ptUi.open.clear();$('#pt-add').open=false;ptSave();renderPointer()},
  'pt-goal'(e){PT.goal=+e.dataset.g;ptSave();ptGoalPane(ptSummary());const b=document.querySelector(`#pt-goals [data-g="${PT.goal}"]`);if(b)b.focus()},
  'pt-add'(){
    const n=$('#pt-n').value.trim(),c=+$('#pt-c').value,i=+$('#pt-i').value,x=+$('#pt-e').value;
    if(!n){toast('Give the subject a name',{type:'warning'});$('#pt-n').focus();return}
    if(!ptNum(c,.5,20)||c*2%1){toast('Credits should be between 0.5 and 20, in halves',{type:'warning'});$('#pt-c').focus();return}
    if(!ptNum(i,0,500)||!ptNum(x,0,500)||i+x<=0){toast('Enter how many marks it is out of',{type:'warning'});$('#pt-i').focus();return}
    const s=ptSet(),id='u'+Date.now();s.x.push({id,n:n.slice(0,60),c,i,e:x});$('#pt-n').value='';$('#pt-add').open=false;ptUi.open.add(id);ptSave();renderPointer();
    const el=document.querySelector(`#pt-list [data-r="${id}"]`);if(el)el.scrollIntoView({behavior:RM?'auto':'smooth',block:'center'});
  },
  'pt-rm'(e){
    const prev=JSON.stringify(PT),s=ptSet(),r=e.dataset.r,w=ptRows().find(x=>x.id===r);if(!w)return;
    if(r[0]==='u')s.x=s.x.filter(a=>a.id!==r);else s.h.push(r);delete s.m[r];ptSave();renderPointer();
    toast(`${ptFull(w)} removed`,{label:'Undo',ms:6000,fn(){PT=JSON.parse(prev);ptSave();renderPointer()}});
  },
  'pt-clear'(){
    const prev=JSON.stringify(PT),s=ptSet();s.m={};s.h=[];ptUi.open.clear();ptSave();renderPointer();
    toast('Marks cleared, and removed subjects are back',{type:'success',label:'Undo',ms:7000,fn(){PT=JSON.parse(prev);ptSave();renderPointer()}});
  }
});
document.querySelectorAll('header .ml-auto .btn[aria-label]:not([title])').forEach(b=>b.title=b.getAttribute('aria-label'));
if(!$('#app').hidden){if(String(ui.tab).startsWith('pt-'))renderPointer();else if(ui.tab==='home')renderHome()}
</script>'''
t = rep(t, '</body>', SCRIPT + '</body>', label='pt script')

CSS = CSS.replace('</style>', r'''
/* ===== pointer ===== */
html[data-sec=pointer] #greet-wrap,html[data-sec=pointer] #warning-banner-container{display:none}
html main#view-pointer,html #pt-main{gap:26px}
html[data-view-mode=mobile] main#view-pointer{order:3;padding-top:22px;padding-bottom:20px}
html[data-view-mode=mobile] main#view-pointer,html[data-view-mode=mobile] #pt-main{gap:22px}
html .sec-sw{grid-template-columns:repeat(4,auto)!important}
/* four sections need more room in the computer header: drop icons first, then the words on two buttons (still read aloud) */
@media (max-width:1439px){html:not([data-view-mode=mobile]) .sec-sw button svg{display:none}}
@media (max-width:1299px){html:not([data-view-mode=mobile]) header .ml-auto .btn span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}
.pt-card{padding:20px;border-radius:var(--r-core);background:var(--paper-2);box-shadow:var(--hi),0 0 0 var(--ring) var(--shell),0 0 0 calc(var(--ring) + 1px) var(--hair),var(--lift)}
.pt-h{margin:0;font:800 1.45rem/1.15 var(--display);letter-spacing:-.04em}
.pt-sub{margin:8px 0 18px;max-width:60ch;font-size:15px;color:var(--ink-2)}
.pt-depts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.pt-depts button{display:flex;flex-direction:column;gap:4px;min-height:84px;padding:16px;border-radius:18px;text-align:left;background:var(--tint);box-shadow:inset 0 0 0 1px var(--hair);transition:transform .5s var(--ease),box-shadow .4s var(--ease)}
.pt-depts button:hover,.pt-depts button[aria-pressed=true]{box-shadow:inset 0 0 0 2px var(--ink)}
.pt-depts button:active{transform:scale(.98)}
.pt-depts b{font:800 1.2rem/1.1 var(--display);letter-spacing:-.03em}.pt-depts span{font-size:13.5px;line-height:1.35;color:var(--ink-3)}
#xmodal .pt-depts{grid-template-columns:1fr 1fr;gap:8px;max-height:min(64vh,560px);overflow:auto;padding:2px}
#xmodal .pt-depts button{min-height:72px;padding:12px}
.pt-sem{display:grid;grid-template-columns:1fr 1fr;gap:4px;width:min(100%,360px);padding:4px;border-radius:999px;background:var(--shell);box-shadow:inset 0 0 0 1px var(--hair)}
.pt-sem button{height:44px;border-radius:999px;font-weight:600;font-size:15px;color:var(--ink-3);transition:background .4s var(--ease),color .4s var(--ease)}
.pt-sem button[aria-pressed=true]{background:var(--ink);color:var(--paper)}
.pt-kpis{display:grid;grid-template-columns:1.7fr 1fr 1fr 1fr;gap:20px}
.pt-kpi{display:flex;flex-direction:column;justify-content:flex-end;gap:8px;min-width:0;padding:20px;border-radius:var(--r-core);background:var(--paper-2);box-shadow:var(--hi),0 0 0 var(--ring) var(--shell),0 0 0 calc(var(--ring) + 1px) var(--hair),var(--lift)}
.pt-kl{font-weight:600;font-size:14px}.pt-ks{font-size:13px;line-height:1.35;color:var(--ink-3)}
.pt-kpi b{font:800 clamp(1.7rem,2.9vw,2.5rem)/1 var(--display);letter-spacing:-.05em;white-space:nowrap}
.pt-kpi.is-main{background:#06525c;color:#f7f9f8}.pt-kpi.is-main .pt-ks{color:rgba(247,249,248,.82)}
.pt-kpi.is-main b{font-size:clamp(3rem,5.6vw,4.4rem)}
.pt-meter{display:block;height:8px;border-radius:999px;background:rgba(255,255,255,.2);overflow:hidden}
.pt-meter i{display:block;height:100%;border-radius:999px;background:#f7f9f8;transform-origin:left;transform:scaleX(var(--p,0))}
.pt-note{margin:0;padding:14px 18px;border-radius:18px;font-size:14.5px;line-height:1.45;color:var(--ink);background:color-mix(in oklab,var(--ho-warn) 16%,var(--paper-2))}
.pt-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;align-items:start}
.pt-list>.pt-sub{margin:0}
.pt-card.pt-row{padding:0}
.pt-row summary{display:flex;align-items:center;gap:14px;min-height:76px;padding:14px 18px 14px 14px;border-radius:var(--r-core);cursor:pointer;list-style:none}
.pt-card summary::-webkit-details-marker{display:none}
.pt-goal{display:flex;align-items:center;gap:14px;padding:14px 18px 14px 14px}
.pt-badge{display:grid;place-items:center;flex:none;width:48px;height:48px;border-radius:16px;font:800 1.1rem/1 var(--display);letter-spacing:-.03em;color:var(--ink-3);background:var(--tint)}
.pt-badge.is-good{color:var(--tx-ok);background:color-mix(in oklab,var(--ho-ok) 18%,var(--paper-2))}
.pt-badge.is-mid{color:var(--tx-warn);background:color-mix(in oklab,var(--ho-warn) 20%,var(--paper-2))}
.pt-badge.is-low{color:var(--tx-bad);background:color-mix(in oklab,var(--ho-bad) 16%,var(--paper-2))}
.pt-t{flex:1;min-width:0;line-height:1.3}.pt-t b{font-weight:600;font-size:16px;letter-spacing:-.01em}
.pt-t b{margin-right:8px}.pt-t em{display:inline-block;padding:2px 9px;border-radius:999px;font:600 12px/1.5 var(--display);font-style:normal;color:var(--ink-2);background:var(--tint)}
.pt-t small{display:block;margin-top:3px;font-size:13.5px;color:var(--ink-3)}
.pt-chev{flex:none;transition:transform .4s var(--ease)}.pt-row[open] .pt-chev{transform:rotate(180deg)}
.pt-pc{flex:none;font:700 1.05rem/1 var(--display);letter-spacing:-.03em}
.pt-form{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:4px 18px 16px}
.pt-form label{display:flex;flex-direction:column;justify-content:flex-end;gap:6px;font-size:13.5px;font-weight:500;line-height:1.3;color:var(--ink-2)}
.pt-form .field{width:100%;height:50px;padding:0 14px;font-size:17px;font-weight:600;color:var(--ink)}
.pt-form .field[aria-invalid=true]{box-shadow:inset 0 0 0 2px var(--ho-bad)!important}
.pt-err,.pt-warn{margin:0 18px 14px;font-size:14px;line-height:1.4;font-weight:500;color:var(--tx-bad)}
.pt-lad{padding:0 18px}.pt-ll{margin:0 0 8px;font-size:13.5px;color:var(--ink-2)}
.pt-lg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}
.pt-lg>span{display:flex;flex-direction:column;align-items:center;gap:5px;padding:10px 0;border-radius:12px;background:var(--tint)}
.pt-lg b{font:600 13px/1 var(--display);color:var(--ink-2)}.pt-lg i{font:700 1.05rem/1 var(--display);font-style:normal}
.pt-lg .is-ok{background:color-mix(in oklab,var(--ho-ok) 18%,var(--paper-2))}.pt-lg .is-ok i{color:var(--tx-ok)}
.pt-lg .is-no{background:transparent;box-shadow:inset 0 0 0 1px var(--hair)}.pt-lg .is-no b,.pt-lg .is-no i{color:var(--ink-3);font-weight:500}
.pt-rm{display:block;min-height:44px;margin:8px;padding:0 10px;font-size:14px;font-weight:500;color:var(--ink-3);text-decoration:underline;text-underline-offset:3px}
.pt-add summary,.pt-rules summary{display:flex;align-items:center;min-height:32px;font-weight:600;cursor:pointer;list-style:none}
.pt-add .pt-form{padding:18px 0;max-width:620px}.pt-wide{grid-column:1/-1}
.pt-rules ul{display:flex;flex-direction:column;gap:10px;margin:14px 0 2px;padding:0;list-style:none;max-width:72ch;font-size:15px;line-height:1.5;color:var(--ink-2)}
.pt-goals{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:8px;margin:16px 0}
.pt-goals button{height:48px;border-radius:14px;font:700 1.05rem/1 var(--display);background:var(--tint);box-shadow:inset 0 0 0 1px var(--hair)}
.pt-goals button[aria-pressed=true]{background:var(--ink);color:var(--paper)}
.pt-verdict{margin:0;max-width:62ch;font-size:16px;line-height:1.45}
.pt-credit{margin:0;max-width:80ch;font-size:13.5px;line-height:1.5;color:var(--ink-3)}.pt-credit a{color:var(--ink);text-decoration:underline;text-underline-offset:3px}
.pt-dept{flex:none}
#view-pointer summary:focus-visible,#view-pointer button:focus-visible,#xmodal .pt-depts button:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
html .hm-cards{grid-template-columns:repeat(4,minmax(0,1fr))}
@media (max-width:1180px){html .hm-cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* phone layout: one column, big touch targets, the main number on its own row */
html[data-view-mode=mobile] .hm-cards{grid-template-columns:minmax(0,1fr)}
html[data-view-mode=mobile] .pt-list{grid-template-columns:minmax(0,1fr);gap:18px}
html[data-view-mode=mobile] .pt-kpis{grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
html[data-view-mode=mobile] .pt-kpi{padding:14px 12px}html[data-view-mode=mobile] .pt-kpi b{font-size:1.45rem}html[data-view-mode=mobile] .pt-kl{font-size:13px}
html[data-view-mode=mobile] .pt-kpi:not(.is-main) .pt-ks{display:none}
html[data-view-mode=mobile] .pt-kpi.is-main{grid-column:1/-1;padding:20px}html[data-view-mode=mobile] .pt-kpi.is-main b{font-size:3.6rem}
html[data-view-mode=mobile] .pt-sem{width:100%}
html[data-view-mode=mobile] .pt-depts{grid-template-columns:1fr 1fr;gap:10px}
html[data-view-mode=mobile] .pt-goals{grid-template-columns:repeat(4,minmax(0,1fr))}
html[data-view-mode=mobile] .pt-add .btn-primary{width:100%}
html[data-view-mode=mobile] .sec-sw button{padding:0 4px;font-size:13px}
html[data-view-mode=mobile] #bnav[data-sec=home] button{font-size:11px;letter-spacing:-.01em}
@media (max-width:350px){html[data-view-mode=mobile] .sec-sw button{font-size:11.5px;padding:0 1px}html[data-view-mode=mobile] #bnav[data-sec=home] button{font-size:9.5px}.pt-lg{gap:4px}html[data-view-mode=mobile] .pt-kpis{gap:14px}html[data-view-mode=mobile] .pt-kpi:not(.is-main){padding:12px 8px}html[data-view-mode=mobile] .pt-kpi:not(.is-main) b{font-size:1.15rem}html[data-view-mode=mobile] .pt-kl{font-size:12px}}
@media (prefers-reduced-motion:reduce){.pt-chev,.pt-depts button,.pt-sem button{transition:none}}
''' + '</style>', 1)
