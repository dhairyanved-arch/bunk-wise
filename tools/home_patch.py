# Run by build_v5.py (exec) for every build, after as_patch.py and before hv_patch.py.
# Adds: the Home page (summary cards + calendar with day details), the logo as the Home button, Home as the landing page,
# and "Try with sample data" (a reversible test run). Works on the globals `t` (page) and `CSS`.

# ---- H1. navigation: Home is a fourth "section" with one tab; the logo goes there ----
t = rep(t, "['as-overview','Summary']],last:{}};", "['as-overview','Summary']],home:[['home','Home']],last:{}};", label='hm nav')
t = rep(t, "t.startsWith('as-')?'assignments':'attendance'}", "t.startsWith('as-')?'assignments':t==='home'?'home':'attendance'}", label='hm secOf')
t = rep(t, "const items=NAV[sec];\n    bn.innerHTML=items.map(([k,l])=>`<button type=\"button\" data-act=\"switch-tab\" data-tab=\"${k}\">${svgI(k)}${l}</button>`).join('')",
    "const HS={log:'attendance','ex-budget':'expenses','as-tasks':'assignments'},items=sec==='home'?[['log','Attendance'],['ex-budget','Expenses'],['as-tasks','Assignments']]:NAV[sec];\n"
    "    bn.innerHTML=items.map(([k,l])=>sec==='home'?`<button type=\"button\" data-act=\"switch-sec\" data-sec=\"${HS[k]}\">${svgI(k)}${l}</button>`:`<button type=\"button\" data-act=\"switch-tab\" data-tab=\"${k}\">${svgI(k)}${l}</button>`).join('')",
    label='hm bnav')
t = rep(t, "if(ui.tab==='log')renderLog();else if(String(ui.tab).startsWith('ex-'))",
    "if(ui.tab==='log')renderLog();else if(ui.tab==='home'){if(typeof renderHome==='function')renderHome()}else if(String(ui.tab).startsWith('ex-'))", label='hm render')
t = rep(t, "$('#view-assignments').hidden=!String(t).startsWith('as-');", "$('#view-assignments').hidden=!String(t).startsWith('as-');$('#view-home').hidden=t!=='home';", label='hm setTab')
t = rep(t, "ui.month=d.slice(0,7);setTab('log');const g=$('#greet-wrap')", "ui.month=d.slice(0,7);setTab('home');const g=$('#greet-wrap')", label='hm go-home')
t = rep(t, "$('#sim-toggle').checked=false;setTab('log');", "$('#sim-toggle').checked=false;setTab('home');", label='hm landing')

# ---- H2. the Home section ----
HOME = '''<main id="view-home" role="region" aria-label="Home" hidden class="relative max-w-6xl w-full mx-auto px-5 sm:px-6 py-8 flex flex-col gap-5">
    <div class="hm-top"><p class="as-eyebrow" id="hm-date"></p><h2 id="hm-greet">Hello.</h2><p id="hm-sub" class="hm-lead"></p></div>
    <div id="hm-cards" class="hm-cards"></div>
    <div class="hm-grid">
      <section class="hm-cal" aria-label="Calendar"><div class="hm-calh"><h3 id="hm-month" class="hm-mt"></h3><div class="hm-calb"><button type="button" class="btn btn-secondary btn-sm btn-icon" data-act="hm-prev" aria-label="Previous month">&#8249;</button><button type="button" class="btn btn-secondary btn-sm" data-act="hm-today">Today</button><button type="button" class="btn btn-secondary btn-sm btn-icon" data-act="hm-next" aria-label="Next month">&#8250;</button></div></div>
        <div class="hm-wk" aria-hidden="true"><span>Mon</span><span>Tue</span><span>Wed</span><span>Thu</span><span>Fri</span><span>Sat</span><span>Sun</span></div>
        <div id="hm-grid" class="hm-days"></div>
        <div class="hm-leg" aria-label="Legend"><span><i class="hm-a is-pre"></i>Present</span><span><i class="hm-a is-abs"></i>Absent</span><span><i class="hm-a is-mix"></i>Mixed</span><span><i class="hm-a is-unl"></i>Not logged</span><span><i class="hm-s"></i>Assignment due</span><span><i class="hm-e" style="--w:1"></i>Spending</span></div></section>
      <section id="hm-day" class="hm-day" aria-live="polite"></section>
    </div>
  </main>
  '''
t = rep(t, '<section id="as-remind" class="as-remind"', HOME + '<section id="as-remind" class="as-remind"', label='hm main')

# ---- H3. Settings: a reversible test run ----
t = rep(t, '<section class="flex flex-col gap-2"><div class="text-xs font-medium text-zinc-300">Reminders</div>',
        '<section class="flex flex-col gap-2"><div class="text-xs font-medium text-zinc-300">Test run</div><p class="text-sm text-zinc-300">${bwSampleNote()}</p>${bwSampleBtn()}</section>\\n<section class="flex flex-col gap-2"><div class="text-xs font-medium text-zinc-300">Reminders</div>', label='hm settings')
t = rep(t, "'ho_last_extra','bw_expenses','bw_assignments'", "'ho_last_extra','bw_expenses','bw_assignments','bw_sample','bw_pre_sample'", label='hm reset')

SCRIPT = r'''<script>
/* ===== Bunk Wise · Home ===== */
const hmUi={month:TODAY.slice(0,7),sel:TODAY};
const hmSvg=k=>`<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${NI[k]}</svg>`;
const HM_ARROW='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>';
const hmGreet=()=>{const h=new Date().getHours();return h<5?'Still up':h<12?'Good morning':h<17?'Good afternoon':'Good evening'};
const hmSt=x=>x&&typeof x==='object'?x.status:x;
const hmPlural=(n,w)=>`${n} ${w==='class'?(n===1?'class':'classes'):w+(n===1?'':'s')}`;

function hmCards(){
  const v=view(),t=T(),pct=v.pct,safe=v.rows.reduce((a,r)=>a+r.can,0),low=lowN(v),unl=ST.unlogged.length,bk=pct==null?'ok':band(pct*100,t);
  const att=`<button type="button" class="hm-card" data-act="hm-go" data-to="log" aria-label="Open attendance"><span class="hm-ch"><span class="hm-ci">${hmSvg('log')}</span><span class="hm-ct">Attendance</span><span class="hm-go">${HM_ARROW}</span></span><span class="hm-big num">${pct==null?'—':(pct*100).toFixed(1)+'<small>%</small>'}</span><span class="hm-sub">${pct==null?'Nothing logged yet. Mark a class to start.':`${hmPlural(safe,'safe bunk')} · ${low?hmPlural(low,'subject')+' under '+t+'%':'every subject on target'}`}</span><span class="hm-meter" role="img" aria-label="Overall attendance against the ${t}% target"><i style="--p:${pct==null?0:Math.min(1,pct)};--c:var(--ho-${bk})"></i><b style="left:${t}%"></b></span>${unl?`<span class="hm-note">${hmPlural(unl,'day')} still to log</span>`:'<span class="hm-note is-ok">Everything logged</span>'}</button>`;
  const mo=TODAY.slice(0,7),s=exStats(mo),B=EX.budget,pc=B?s.tot/B:0;
  const days=Array.from({length:7},(_,i)=>{const d=addD(TODAY,i-6);return EX.items.filter(x=>x.d===d).reduce((a,x)=>a+x.amt,0)}),mx=Math.max(...days,1);
  const viz=B?`<span class="hm-meter" role="img" aria-label="${Math.round(pc*100)}% of the monthly budget used"><i style="--p:${Math.min(1,pc)};--c:var(--${pc>1?'ho-bad':pc>=.8?'ho-warn':'ho-info'})"></i></span>`:`<span class="hm-spark" role="img" aria-label="Spending over the last 7 days">${days.map(x=>`<i style="--h:${x/mx}"></i>`).join('')}</span>`;
  const exp=`<button type="button" class="hm-card" data-act="hm-go" data-to="ex-overview" aria-label="Open expenses"><span class="hm-ch"><span class="hm-ci">${hmSvg('ex-budget')}</span><span class="hm-ct">Expenses</span><span class="hm-go">${HM_ARROW}</span></span><span class="hm-big num">${inr(s.tot)}</span><span class="hm-sub">${B?(pc>1?`${inr(s.tot-B)} over a ${inr(B)} budget`:`${inr(B-s.tot)} left of ${inr(B)}`):'This month. No budget set yet.'}</span>${viz}<span class="hm-note${pc>1?' is-bad':''}">${s.tot?`${inr(days[6])} today`:'Nothing spent yet'}</span></button>`;
  const c=asCounts();
  const asub=c.over||c.today?[c.over?`${c.over} overdue`:'',c.today?`${c.today} due today`:''].filter(Boolean).join(' · '):c.week?`${hmPlural(c.week,'item')} due this week`:c.pending?'Nothing due this week':c.total?'All done. Nice.':'Nothing added yet.';
  const asn=`<button type="button" class="hm-card" data-act="hm-go" data-to="as-tasks" aria-label="Open assignments"><span class="hm-ch"><span class="hm-ci">${hmSvg('as-tasks')}</span><span class="hm-ct">Assignments</span><span class="hm-go">${HM_ARROW}</span></span><span class="hm-big num">${c.pending}<small>to do</small></span><span class="hm-sub${c.over?' is-bad':''}">${asub}</span><span class="hm-meter" role="img" aria-label="${c.done} of ${c.total} done"><i style="--p:${c.total?c.done/c.total:0};--c:var(--ho-ok)"></i></span><span class="hm-note">${c.total?`${c.done} of ${c.total} done`:'Add your first one'}</span></button>`;
  return att+exp+asn;
}
function hmDayInfo(d,exBy,asBy){
  const cl=classesOn(d),L=logs[d]||{};let a='';
  if(cl.length&&d<=TODAY){const st=cl.map(c=>hmSt(L[c.i])||''),real=st.filter(x=>x==='P'||x==='A'),p=real.filter(x=>x==='P').length,ab=real.length-p;
    a=!real.length?(st.every(x=>x==='C')?'':'unl'):ab&&p?'mix':ab?'abs':'pre'}
  const as=asBy[d]||[],ex=exBy[d]||[],tot=ex.reduce((s,x)=>s+x.amt,0),pend=as.filter(x=>!x.done).length,bits=[];
  if(a)bits.push({pre:'all present',abs:'all absent',mix:'mixed attendance',unl:'classes not logged'}[a]);
  if(as.length)bits.push(hmPlural(as.length,'assignment')+' due');
  if(ex.length)bits.push(inr(tot)+' spent');
  if(HOL.has(d))bits.push('holiday');
  return{a,as,ex,tot,pend,bits};
}
function hmCalHtml(){
  const m=hmUi.month,first=m+'-01',lead=wdOf(first)-1,n=daysIn(m),exBy={},asBy={};
  EX.items.forEach(x=>{if(x.d.startsWith(m))(exBy[x.d]=exBy[x.d]||[]).push(x)});
  AS.items.forEach(x=>{if(x.d.startsWith(m))(asBy[x.d]=asBy[x.d]||[]).push(x)});
  const maxEx=Math.max(1,...Object.values(exBy).map(a=>a.reduce((s,x)=>s+x.amt,0)));
  let h='';for(let i=0;i<lead;i++)h+='<span class="hm-d is-blank" aria-hidden="true"></span>';
  for(let k=1;k<=n;k++){
    const d=m+'-'+pad(k),i=hmDayInfo(d,exBy,asBy),marks=[];
    if(i.a)marks.push(`<i class="hm-a is-${i.a}"></i>`);
    if(i.as.length)marks.push(`<i class="hm-s${i.pend?(d<TODAY?' is-over':''):' is-done'}"></i>`);
    if(i.ex.length)marks.push(`<i class="hm-e" style="--w:${Math.min(1,i.tot/maxEx).toFixed(2)}"></i>`);
    h+=`<button type="button" class="hm-d${d===TODAY?' is-today':''}${d===hmUi.sel?' is-sel':''}${HOL.has(d)?' is-hol':''}" data-act="hm-pick" data-d="${d}" aria-pressed="${d===hmUi.sel}" aria-label="${fmt(d,{weekday:'long',day:'numeric',month:'long'})}${i.bits.length?': '+i.bits.join(', '):''}"><span class="hm-n num">${k}</span><span class="hm-m">${marks.join('')}</span></button>`;
  }
  return h;
}
function hmDayHtml(){
  const d=hmUi.sel,cl=classesOn(d),L=logs[d]||{},hol=HOL.has(d),fut=d>TODAY;
  const hn=hol?((config.holidays.find(h=>h.date===d)||{}).name||'Holiday'):'';
  const as=AS.items.filter(x=>x.d===d).sort(asSort),ex=EX.items.filter(x=>x.d===d),tot=ex.reduce((a,x)=>a+x.amt,0);
  const lab={P:'Present',A:'Absent',C:'Cancelled'};
  const classes=hol?`<p class="hm-empty">${esc(hn)}. No classes.</p>`:!cl.length?'<p class="hm-empty">No classes scheduled.</p>':cl.map(c=>{const s=SUB[c.sid],st=hmSt(L[c.i]);
    return`<div class="hm-cl"><div class="hm-cn"><i class="ex-dot" style="background:${s.color}"></i><span>${esc(s.name)}</span></div><div class="hm-cb" role="group" aria-label="Attendance for ${esc(s.name)}">${['P','A','C'].map(k=>`<button type="button" data-act="hm-mark" data-d="${d}" data-i="${c.i}" data-s="${k}" aria-pressed="${st===k}" aria-label="${lab[k]}" ${fut?'disabled':''}>${k}</button>`).join('')}</div></div>`}).join('');
  const nLogged=cl.filter(c=>hmSt(L[c.i])).length;
  return`<div class="hm-dh"><p class="hm-dw">${fmt(d,{weekday:'long'})}${d===TODAY?'<span class="hm-tag">Today</span>':''}</p><h3 class="hm-dd">${fmt(d,{day:'numeric',month:'long'})}</h3></div>
<div class="hm-sec"><div class="hm-sh"><h4>Classes</h4><span class="hm-cnt num">${cl.length?`${nLogged}/${cl.length} logged`:''}</span>${cl.length?btn('Open in log',{act:'hm-open-log',s:'sm',cls:'ml-auto'}):''}</div>${classes}${fut&&cl.length?'<p class="hm-hint">You can mark classes once the day arrives.</p>':''}</div>
<div class="hm-sec"><div class="hm-sh"><h4>Assignments due</h4><span class="hm-cnt num">${as.length||''}</span>${btn('+ Add',{act:'hm-add-as',s:'sm',cls:'ml-auto'})}</div>${as.length?`<div class="flex flex-col gap-2">${as.map(asRow).join('')}</div>`:'<p class="hm-empty">Nothing due.</p>'}</div>
<div class="hm-sec"><div class="hm-sh"><h4>Spending</h4><span class="hm-cnt num">${tot?inr(tot):''}</span>${fut?'':btn('+ Add',{act:'hm-add-ex',s:'sm',cls:'ml-auto'})}</div>${ex.length?`<div class="flex flex-col gap-2">${ex.map(x=>`<button type="button" class="hm-ex" data-act="ex-edit" data-id="${esc(x.id)}"><i class="ex-dot" style="background:${exVar(x.cat)}"></i><span class="hm-exn">${esc(x.note||exCat(x.cat).name)}<small>${esc(exCat(x.cat).name)} · ${exMeth(x.m)}</small></span><span class="num hm-exa">${inr(x.amt)}</span></button>`).join('')}</div>`:`<p class="hm-empty">${fut?'Nothing yet.':'Nothing spent.'}</p>`}</div>`;
}
function renderHome(){
  if(!config||!$('#view-home'))return;
  const name=(config.profile&&config.profile.name)||'',cl=classesOn(TODAY).length,due=AS.items.filter(x=>!x.done&&x.d<=TODAY).length;
  const spent=EX.items.filter(x=>x.d===TODAY).reduce((a,x)=>a+x.amt,0);
  $('#hm-date').textContent=fmt(TODAY,{weekday:'long',day:'numeric',month:'long'});
  $('#hm-greet').textContent=name?`${hmGreet()}, ${name}.`:`${hmGreet()}.`;
  $('#hm-sub').textContent=[HOL.has(TODAY)?'A holiday today':cl?hmPlural(cl,'class')+' today':'No classes today',due?`${due} to hand in`:'nothing due',spent?inr(spent)+' spent':'nothing spent'].join(' · ');
  $('#hm-cards').innerHTML=hmCards();
  $('#hm-month').textContent=fmt(hmUi.month+'-01',{month:'long',year:'numeric'});
  $('#hm-grid').innerHTML=hmCalHtml();
  $('#hm-day').innerHTML=hmDayHtml();
}
function hmMark(d,i,s){logs[d]=logs[d]||{};const cur=logs[d][i];if(cur&&typeof cur==='object')cur.status=cur.status===s?null:s;else if(cur===s)delete logs[d][i];else logs[d][i]=s;if(!Object.keys(logs[d]).length)delete logs[d];save();render()}
Object.assign(A,{
  'hm-go'(e){setTab(e.dataset.to);window.scrollTo(0,0)},
  'hm-pick'(e){hmUi.sel=e.dataset.d;const m=hmUi.sel.slice(0,7);if(m!==hmUi.month)hmUi.month=m;renderHome();if(isMob()){const p=$('#hm-day');if(p)p.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'})}},
  'hm-prev'(){hmUi.month=shiftMon(hmUi.month,-1);renderHome()},
  'hm-next'(){hmUi.month=shiftMon(hmUi.month,1);renderHome()},
  'hm-today'(){hmUi.month=TODAY.slice(0,7);hmUi.sel=TODAY;renderHome()},
  'hm-mark'(e){hmMark(e.dataset.d,e.dataset.i,e.dataset.s)},
  'hm-open-log'(){const d=hmUi.sel;ui.sel=d;ui.week=monOf(d);ui.month=d.slice(0,7);setTab('log');window.scrollTo(0,0)},
  'hm-add-as'(){asUi.edit=null;asUi.preDate=hmUi.sel;asModal()},
  'hm-add-ex'(){A['ex-go-add']();const di=$('#ex-date');if(di&&hmUi.sel<=TODAY)di.value=hmUi.sel}
});

/* ===== sample data: a reversible test run ===== */
function bwSampleData(){
  const rnd=(()=>{let a=20261202;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})();
  const pick=a=>a[Math.floor(rnd()*a.length)],subs=activeSubs(),rate=[.9,.72,.84,.58,.78,.93,.7,.64,.82,.76,.66,.88];
  const L={},keys=[];
  for(let d=config.semester.startDate;d<TODAY;d=addD(d,1)){const cl=classesOn(d);if(!cl.length)continue;const o={};
    cl.forEach(c=>{const ix=Math.max(0,subs.findIndex(x=>x.id===c.sid)),r=rnd();o[c.i]=r<.04?'C':r<rate[ix%rate.length]?'P':'A'});L[d]=o;keys.push(d)}
  keys.slice(-2).forEach(d=>delete L[d]);
  const cat=id=>EX.cats.some(c=>c.id===id)?id:'other',items=[];let nid=1;
  const spec=[['food',.5,[40,190],['Canteen lunch','Chai and samosa','Vada pav','Dosa','Cold coffee']],['travel',.22,[20,70],['Local train','Auto','Bus']],['books',.06,[80,450],['Graph sheets','Pens','Lab manual']],['fun',.1,[100,600],['Movie','Gaming']],['shop',.07,[150,1200],['T-shirt','Earphones']],['other',.05,[30,200],['Photocopy','Printouts']]];
  const from=(()=>{const s=config.semester.startDate,b=addD(TODAY,-75);return s>b?s:b})();
  for(let d=from;d<=TODAY;d=addD(d,1)){
    if(d.slice(8)==='01')items.push({id:'e'+nid++,d,amt:299,cat:cat('recharge'),m:'upi',note:'Phone recharge'});
    const n=rnd()<.2?0:rnd()<.7?1:rnd()<.92?2:3;
    for(let k=0;k<n;k++){let r=rnd(),acc=0,sp=spec[0];for(const s of spec){acc+=s[1];if(r<=acc){sp=s;break}}
      const amt=Math.round((sp[2][0]+rnd()*(sp[2][1]-sp[2][0]))/5)*5,mm=rnd(),m=mm<.7?'upi':mm<.92?'cash':'card';
      items.push({id:'e'+nid++,d,amt,cat:cat(sp[0]),m,note:pick(sp[3])})}}
  const off=[[0,-4,1,'Tutorial sheet 5','assignment'],[2,-2,0,'Drawing sheet 2','assignment'],[3,0,0,'Lab journal: workshop practice','lab'],[5,0,0,'Pointers lab write-up','lab'],[1,1,0,'Logic gates worksheet','assignment'],[4,3,0,'Mini project: outline','project'],[6,5,0,'Pitch deck draft','project'],[0,6,0,'Unit test 2','test'],[7,8,0,'Fitness log, week 3','assignment'],[5,10,0,'Assignment 3: arrays','assignment'],[2,12,0,'Drawing sheet 3','assignment'],[1,-6,1,'Lab journal: diodes','lab'],[4,-9,1,'Assignment 1','assignment'],[6,-1,1,'Team reflection','assignment'],[3,14,0,'Drawing 4: isometric views','assignment']];
  const as=off.map(([si,o,dn,t,ty],i)=>({id:'a'+(i+1),t,s:subs.length?subs[si%subs.length].id:'',d:addD(TODAY,o),ty,n:'',done:!!dn,dn:dn?addD(TODAY,o-1):''}));
  return{logs:L,ex:{v:1,budget:6000,cats:EX.cats,items,nid},as:{v:1,items:as,nid:as.length+1,rm:AS.rm}};
}
const bwSampleOn=()=>{try{return localStorage.getItem('bw_sample')==='1'}catch(e){return false}};
const bwSampleNote=()=>bwSampleOn()?'Sample classes, expenses and assignments are loaded. Remove them to bring your own data back.':'See how everything looks with sample classes, expenses and assignments. Your own data is kept safe and comes back when you remove the sample.';
const bwSampleBtn=()=>bwSampleOn()?btn('Remove sample data',{act:'bw-sample-remove'}):btn('Try with sample data',{act:'bw-sample-load'});
function bwAfterData(){exRenderForm();render();asBadge()}
Object.assign(A,{
  'bw-sample-load'(){
    if(!bwSampleOn()){try{localStorage.setItem('bw_pre_sample',JSON.stringify({logs:localStorage.getItem(K.log),ex:localStorage.getItem('bw_expenses'),as:localStorage.getItem('bw_assignments')}))}catch(e){}}
    const S=bwSampleData();logs=S.logs;save();EX=S.ex;saveEx();AS=S.as;asSave();try{localStorage.setItem('bw_sample','1')}catch(e){}
    closeSettings();hmUi.month=TODAY.slice(0,7);hmUi.sel=TODAY;setTimeout(()=>{bwAfterData();toast('Sample data loaded',{type:'success',label:'Remove',ms:7000,fn(){A['bw-sample-remove']()}})},350);
  },
  'bw-sample-remove'(){
    let p={};try{p=JSON.parse(localStorage.getItem('bw_pre_sample')||'{}')}catch(e){}
    const put=(k,v)=>{try{if(v==null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){}};
    put(K.log,p.logs);put('bw_expenses',p.ex);put('bw_assignments',p.as);put('bw_sample',null);put('bw_pre_sample',null);
    try{logs=cleanLogs(JSON.parse(p.logs||'{}'))}catch(e){logs={}}EX=loadEx();AS=asLoad();
    if(Dlg.cur)closeSettings();setTimeout(()=>{bwAfterData();toast('Sample data removed. Your own data is back.',{type:'success'})},350);
  }
});
asBadge();
if(ui.tab==='home'&&!$('#app').hidden)renderHome();
</script>'''
t = rep(t, '</body>', SCRIPT + '</body>', label='hm script')

# ---- H4. styles ----
CSS = CSS.replace('</style>', r'''
/* ===== home ===== */
html[data-sec=home] #greet-wrap,html[data-sec=home] #warning-banner-container,html[data-sec=home] #subbar nav[role=tablist]{display:none}
html[data-view-mode=mobile] #view-home{order:3;padding-top:14px;padding-bottom:20px;gap:20px}
.hm-top{display:flex;flex-direction:column;align-items:flex-start}
.hm-top h2{margin:0;font-family:var(--display,inherit);font-weight:800;font-size:clamp(2.1rem,6.4vw,3.9rem);line-height:1;letter-spacing:-.05em}
.hm-lead{margin:14px 0 0;max-width:60ch;font-size:1.05rem;color:var(--ink-2)}
.hm-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.hm-card{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:6px;padding:22px;border-radius:var(--r-core,22px);text-align:left;background:var(--paper-2);color:var(--ink);
  box-shadow:var(--hi,none),0 0 0 var(--ring,6px) var(--shell,transparent),0 0 0 calc(var(--ring,6px) + 1px) var(--hair,transparent),var(--lift,none);transition:transform .6s var(--ease,ease)}
.hm-card:active{transform:scale(.985)}
@media (hover:hover){.hm-card:hover{transform:translateY(-3px)}.hm-card:hover .hm-go{transform:translate(2px,-2px) scale(1.06);background:var(--ink);color:var(--paper)}}
.hm-ch{display:flex;align-items:center;gap:12px;width:100%;margin-bottom:10px}
.hm-ci{display:grid;place-items:center;width:42px;height:42px;border-radius:14px;background:var(--tint,var(--paper-3));color:var(--ink)}
.hm-ct{font:700 .8rem/1 var(--display,inherit);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3)}
.hm-go{display:grid;place-items:center;margin-left:auto;width:38px;height:38px;border-radius:50%;background:var(--tint,var(--paper-3));transition:transform .6s var(--ease,ease),background .4s var(--ease,ease),color .4s}
.hm-big{font:800 clamp(2.4rem,5vw,3.3rem)/1 var(--display,inherit);letter-spacing:-.05em}
.hm-big small{margin-left:6px;font:600 1rem/1 var(--display,inherit);letter-spacing:0;color:var(--ink-3)}
.hm-sub{font-size:15px;line-height:1.4;color:var(--ink-2)}
.hm-sub.is-bad{color:var(--tx-bad)}
.hm-meter{position:relative;display:block;width:100%;height:10px;margin-top:12px;border-radius:999px;background:var(--hair,rgba(0,0,0,.1))}
.hm-meter i{position:absolute;inset:0;border-radius:999px;background:var(--c,var(--ink));transform-origin:left;transform:scaleX(var(--p,0));transition:transform .9s var(--ease,ease)}
.hm-meter b{position:absolute;top:-4px;bottom:-4px;width:3px;margin-left:-1.5px;border-radius:2px;background:var(--ink)}
.hm-spark{display:flex;align-items:flex-end;gap:6px;width:100%;height:34px;margin-top:10px}
.hm-spark i{flex:1;height:calc(6px + var(--h,0)*28px);border-radius:6px;background:var(--ho-info)}
.hm-note{margin-top:2px;font:600 13px/1.3 var(--display,inherit);color:var(--ink-3)}
.hm-note.is-ok{color:var(--tx-ok)}.hm-note.is-bad{color:var(--tx-bad)}
.hm-grid{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:28px;align-items:start}
.hm-cal,.hm-day{padding:24px;border-radius:var(--r-core,22px);background:var(--paper-2);
  box-shadow:var(--hi,none),0 0 0 var(--ring,6px) var(--shell,transparent),0 0 0 calc(var(--ring,6px) + 1px) var(--hair,transparent),var(--lift,none)}
.hm-day{position:sticky;top:calc(var(--header-h,140px) + 16px)}
.hm-calh{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:16px}
.hm-mt{margin:0;font:800 1.5rem/1 var(--display,inherit);letter-spacing:-.04em}
.hm-calb{display:flex;gap:8px;align-items:center}
.hm-wk{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;margin-bottom:8px;text-align:center;font:600 12px/1 var(--display,inherit);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3)}
.hm-days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}
.hm-d{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:6px;min-height:64px;padding:9px 2px 6px;border-radius:16px;background:var(--tint,var(--paper-3));color:var(--ink);transition:background .4s var(--ease,ease),transform .4s var(--ease,ease),color .4s}
.hm-d.is-blank{background:transparent;pointer-events:none}
.hm-d.is-hol{background:color-mix(in oklab,var(--ho-info) 14%,var(--paper-2))}
.hm-d.is-today{box-shadow:inset 0 0 0 2px var(--ink)}
.hm-d.is-sel{background:var(--ink);color:var(--paper)}
.hm-d:active{transform:scale(.95)}
.hm-n{font:700 15px/1 var(--display,inherit);letter-spacing:-.02em}
.hm-m{display:flex;align-items:center;justify-content:center;gap:4px;min-height:9px}
.hm-a{display:inline-block;flex:none;width:9px;height:9px;border-radius:50%}
.hm-a.is-pre{background:var(--ho-ok)}.hm-a.is-abs{background:var(--ho-bad)}.hm-a.is-mix{background:var(--ho-warn)}
.hm-a.is-unl{background:transparent;box-shadow:inset 0 0 0 1.6px var(--ink-3)}
.hm-s{display:inline-block;flex:none;width:9px;height:9px;border-radius:3px;background:var(--ink)}
.hm-s.is-over{background:var(--ho-bad)}.hm-s.is-done{background:transparent;box-shadow:inset 0 0 0 1.6px var(--ink-3)}
.hm-e{display:inline-block;flex:none;width:calc(7px + var(--w,0)*9px);height:4px;border-radius:2px;background:var(--ho-info)}
.hm-d.is-sel .hm-a.is-unl,.hm-d.is-sel .hm-s.is-done{box-shadow:inset 0 0 0 1.6px var(--paper)}
.hm-d.is-sel .hm-s:not(.is-over):not(.is-done){background:var(--paper)}
.hm-d.is-sel .hm-e{background:var(--paper)}
.hm-leg{display:flex;flex-wrap:wrap;gap:8px 16px;margin-top:18px;font-size:13px;color:var(--ink-3)}
.hm-leg span{display:inline-flex;align-items:center;gap:7px}
.hm-dh{margin-bottom:6px}
.hm-dw{display:flex;align-items:center;gap:10px;margin:0 0 6px;font:600 .8rem/1 var(--display,inherit);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3)}
.hm-tag{padding:4px 9px;border-radius:999px;background:var(--ink);color:var(--paper);letter-spacing:.08em;font-size:.7rem}
.hm-dd{margin:0;font:800 1.9rem/1 var(--display,inherit);letter-spacing:-.045em}
.hm-sec{display:flex;flex-direction:column;gap:10px;margin-top:20px}
.hm-sh{display:flex;align-items:center;gap:10px;min-height:38px}
.hm-sh h4{margin:0;font:700 .95rem/1 var(--display,inherit);letter-spacing:-.01em}
.hm-cnt{font-size:13px;color:var(--ink-3)}
.hm-empty,.hm-hint{margin:0;font-size:14.5px;color:var(--ink-3)}
.hm-cl{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 10px 10px 14px;border-radius:16px;background:var(--tint,var(--paper-3))}
.hm-cn{display:flex;align-items:center;gap:10px;min-width:0;font-weight:600;font-size:15px;line-height:1.25}
.hm-cn span{overflow-wrap:anywhere}
.hm-cb{display:flex;gap:6px;flex:none}
.hm-cb button{min-width:42px;height:42px;border-radius:999px;font:700 14px/1 var(--display,inherit);background:var(--paper-2);color:var(--ink);box-shadow:inset 0 0 0 1px var(--hair,rgba(0,0,0,.1));transition:background .4s var(--ease,ease),color .4s,transform .4s var(--ease,ease)}
.hm-cb button:active{transform:scale(.94)}
.hm-cb button[aria-pressed=true][data-s=P]{background:var(--tx-ok);color:#fff;box-shadow:none}
.hm-cb button[aria-pressed=true][data-s=A]{background:var(--tx-bad);color:#fff;box-shadow:none}
.hm-cb button[aria-pressed=true][data-s=C]{background:var(--ink);color:var(--paper);box-shadow:none}
.hm-cb button:disabled{opacity:.4}
.hm-ex{display:flex;align-items:center;gap:12px;width:100%;padding:12px 14px;border-radius:16px;background:var(--tint,var(--paper-3));text-align:left}
.hm-exn{flex:1;min-width:0;font-weight:600;font-size:15px;line-height:1.25}
.hm-exn small{display:block;margin-top:2px;font-weight:400;font-size:13px;color:var(--ink-3)}
.hm-exa{font:700 15px/1 var(--display,inherit)}
@media (max-width:900px){.hm-cards{grid-template-columns:1fr;gap:20px}.hm-grid{grid-template-columns:1fr;gap:24px}.hm-day{position:static}}
@media (max-width:520px){.hm-cal,.hm-day{padding:18px}.hm-days,.hm-wk{gap:4px}.hm-d{min-height:58px;border-radius:14px;padding-top:8px}.hm-n{font-size:14px}.hm-card{padding:20px}}
@media (prefers-reduced-motion:reduce){.hm-card,.hm-d,.hm-meter i{transition:none}}
</style>''', 1)
