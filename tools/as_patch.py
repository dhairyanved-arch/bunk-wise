# Run by build_v5.py (exec) for every build, before hv_patch.py. Adds the Assignments section (third section next to
# Attendance and Expenses). Works on the globals `t` (page) and `CSS`. Stored on the device under "bw_assignments".

# ---- A1. wiring: new section id "assignments", tab ids start with "as-" ----
t = rep(t, "const NAV={attendance:[['log','Log'],['analytics','Analytics']],expenses:[['ex-overview','Overview'],['ex-tx','Transactions'],['ex-budget','Budget']],last:{}};",
        "const NAV={attendance:[['log','Log'],['analytics','Analytics']],expenses:[['ex-overview','Overview'],['ex-tx','Transactions'],['ex-budget','Budget']],assignments:[['as-tasks','To do'],['as-overview','Summary']],last:{}};", label='as nav')
t = rep(t, "const secOf=t=>String(t).startsWith('ex-')?'expenses':'attendance';",
        "const secOf=t=>{t=String(t);return t.startsWith('ex-')?'expenses':t.startsWith('as-')?'assignments':'attendance'};", label='as secOf')
t = rep(t, "$('#view-expenses').hidden=!String(t).startsWith('ex-');",
        "$('#view-expenses').hidden=!String(t).startsWith('ex-');$('#view-assignments').hidden=!String(t).startsWith('as-');", label='as setTab')
t = rep(t, "}else renderAnalytics()}\nfunction resetSimState",
        "}else if(String(ui.tab).startsWith('as-')){if(typeof renderAssignments==='function')renderAssignments()}else renderAnalytics();if(typeof asBadge==='function')asBadge()}\nfunction resetSimState", label='as render')
t = rep(t, "const ok=[...NAV.attendance,...NAV.expenses].some(", "const ok=[...NAV.attendance,...NAV.expenses,...NAV.assignments].some(", label='as nav restore')
t = rep(t, "const NI={\n  log:",
        "const NI={\n  'as-overview':'<rect x=\"3\" y=\"3\" width=\"7\" height=\"9\" rx=\"1\"/><rect x=\"14\" y=\"3\" width=\"7\" height=\"5\" rx=\"1\"/><rect x=\"14\" y=\"12\" width=\"7\" height=\"9\" rx=\"1\"/><rect x=\"3\" y=\"16\" width=\"7\" height=\"5\" rx=\"1\"/>',\n"
        "  'as-tasks':'<path d=\"m9 11 3 3L22 4\"/><path d=\"M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11\"/>',\n  log:", label='as icons')

# ---- A2. section switch: a third button (desktop and phone), and tab buttons for the desktop tab bar ----
CLIP = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="m9 14 2 2 4-4"/></svg>'
t = rep(t, '</svg>Expenses</button></div>',
        '</svg>Expenses</button><button type="button" data-act="switch-sec" data-sec="assignments" aria-pressed="false">' + CLIP + 'Assignments</button></div>', count=2, label='as switch')
TAB = '<button id="tab-as-%s" data-act="switch-tab" data-tab="as-%s" role="tab" aria-controls="view-assignments" aria-selected="false" tabindex="-1" hidden="" class="tab relative h-11 px-4 text-sm motion-safe:transition-colors">%s<span class="bar absolute left-3 right-3 -bottom-px h-[2px] rounded-full bg-zinc-50"></span></button>'
t = rep(t, 'Budget<span class="bar absolute left-3 right-3 -bottom-px h-[2px] rounded-full bg-zinc-50"></span></button></nav>',
        'Budget<span class="bar absolute left-3 right-3 -bottom-px h-[2px] rounded-full bg-zinc-50"></span></button>' + TAB % ('tasks', 'tasks', 'To do') + TAB % ('overview', 'overview', 'Summary') + '</nav>', label='as tabs')

# ---- A3. the section itself ----
MAIN = '''<main id="view-assignments" role="region" aria-label="Assignments" hidden class="relative max-w-6xl w-full mx-auto px-5 sm:px-6 py-8 flex flex-col gap-5">
    <div class="as-top"><div class="min-w-0"><p class="as-eyebrow" id="as-eyebrow"></p><h2 id="as-title">Assignments</h2></div><div class="as-top-r"><button type="button" class="btn btn-secondary btn-icon" data-act="as-rm-open" aria-label="Reminders"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg></button><button type="button" class="btn btn-primary" data-act="as-open">+ Add<span class="ex-long"> assignment</span></button></div></div>
    <div id="as-kpis" class="grid grid-cols-2 lg:grid-cols-4 gap-3"></div>
    <div id="as-pane-ov" class="flex flex-col gap-5" hidden>
      <section class="rounded-xl border border-zinc-800 bg-zinc-900 p-4"><h3 class="text-sm font-semibold mb-3">Next 7 days</h3><div id="as-week" class="as-week"></div></section>
      <div class="grid lg:grid-cols-3 gap-5">
        <section class="lg:col-span-2 rounded-xl border border-zinc-800 bg-zinc-900 p-4"><div class="flex items-center mb-3"><h3 class="text-sm font-semibold">Up next</h3><button type="button" class="btn btn-secondary btn-sm ml-auto" data-act="as-go-tasks">See all</button></div><div id="as-next" class="flex flex-col gap-2"></div></section>
        <section class="rounded-xl border border-zinc-800 bg-zinc-900 p-4"><h3 class="text-sm font-semibold mb-3">By subject</h3><div id="as-subj" class="flex flex-col gap-4"></div></section>
      </div>
    </div>
    <div id="as-pane-tasks" class="flex flex-col gap-6" hidden>
      <div id="as-filter" class="as-chips" role="group" aria-label="Filter by subject"></div>
      <div id="as-list" class="flex flex-col gap-7"></div>
    </div>
  </main>
  '''
t = rep(t, '<nav id="bnav" aria-label="Primary" class="m-only">', MAIN + '<nav id="bnav" aria-label="Primary" class="m-only">', label='as main')
t = rep(t, '<main id="view-log" role="tabpanel"', '<section id="as-remind" class="as-remind" hidden aria-live="polite"></section>\n\n  <main id="view-log" role="tabpanel"', label='as remind slot')

# ---- A4. data, rendering and actions ----
SCRIPT = r'''<script>
/* ===== Bunk Wise · Assignment tracker =====
   Stored on this device under localStorage "bw_assignments":
   {v:1, items:[{id,t:title,s:subjectId|'',d:'YYYY-MM-DD',ty:'assignment'|'lab'|'project'|'test',n:note,done:bool,dn:'YYYY-MM-DD'|''}], nid}
*/
const ASK='bw_assignments';
const AS_TYPES=[['assignment','Assignment'],['lab','Lab journal'],['project','Project'],['test','Test']];
const asDefault=()=>({v:1,items:[],nid:1,rm:{on:true,t:'08:00'}});
function asClean(o){
  if(!o||typeof o!=='object'||!Array.isArray(o.items))return null;
  const ts=new Set(AS_TYPES.map(x=>x[0]));
  const items=o.items.filter(x=>x&&typeof x.t==='string'&&x.t.trim()&&ISO_RE.test(x.d)).slice(0,600).map(x=>({id:String(x.id),t:x.t.trim().slice(0,80),s:typeof x.s==='string'?x.s:'',d:x.d,ty:ts.has(x.ty)?x.ty:'assignment',n:String(x.n||'').slice(0,160),done:!!x.done,dn:ISO_RE.test(x.dn||'')?x.dn:''}));
  let nid=+o.nid||1;items.forEach(x=>{const n=+String(x.id).replace(/\D/g,'');if(n>=nid)nid=n+1});
  const r=o.rm||{};return{v:1,items,nid,rm:{on:r.on!==false,t:/^([01]\d|2[0-3]):[0-5]\d$/.test(r.t||'')?r.t:'08:00'}};
}
function asLoad(){try{const o=asClean(JSON.parse(localStorage.getItem(ASK)||'null'));if(o)return o}catch(e){}return asDefault()}
let AS=asLoad();
function asSave(){try{localStorage.setItem(ASK,JSON.stringify(AS))}catch(e){toast('Could not save assignments',{type:'danger'})}}
function applyAsIn(x){const c=asClean(x);if(!c)return;AS=c;try{localStorage.setItem(ASK,JSON.stringify(c))}catch(e){}}
const asUi={filter:'',showDone:false,edit:null,sub:'',ty:'assignment'};
const AS_CHECK='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5 10 17.5 19 7"/></svg>';

/* ---------- helpers ---------- */
const asDiff=d=>Math.round((pd(d)-pd(TODAY))/864e5);
const asSubj=id=>id&&SUB[id]?SUB[id]:null;
const asTypeName=k=>(AS_TYPES.find(x=>x[0]===k)||AS_TYPES[0])[1];
const asSort=(a,b)=>a.d<b.d?-1:a.d>b.d?1:String(a.id).localeCompare(String(b.id),undefined,{numeric:true});
function asWhen(d){
  const n=asDiff(d);
  if(n<0)return{t:`${-n}d overdue`,k:'over'};
  if(n===0)return{t:'Today',k:'today'};
  if(n===1)return{t:'Tomorrow',k:'soon'};
  if(n<=6)return{t:fmt(d,{weekday:'long'}),k:'soon'};
  return{t:fmt(d,{day:'numeric',month:'short'}),k:'later'};
}
function asCounts(){
  const p=AS.items.filter(x=>!x.done);
  return{over:p.filter(x=>asDiff(x.d)<0).length,today:p.filter(x=>asDiff(x.d)===0).length,week:p.filter(x=>{const n=asDiff(x.d);return n>=1&&n<=7}).length,pending:p.length,done:AS.items.length-p.length,total:AS.items.length};
}
function asBadge(){
  const n=AS.items.filter(x=>!x.done&&x.d<=TODAY).length;
  document.querySelectorAll('[data-act=switch-sec][data-sec=assignments]').forEach(b=>{
    if(n)b.dataset.n=n>9?'9+':String(n);else delete b.dataset.n;
    b.setAttribute('aria-label','Assignments'+(n?`, ${n} due or overdue`:''));
  });
  if(typeof asRemindCard==='function'){asRemindCard();asDeskRefresh()}
}
function asRow(x){
  const s=asSubj(x.s),w=asWhen(x.d);
  const meta=`<i class="ex-dot" style="background:${s?s.color:'var(--paper-4)'}"></i>${esc(s?(s.code||s.name):'Other')} · ${asTypeName(x.ty)}`;
  return`<div class="as-row${x.done?' is-done':''}"><button type="button" class="as-check" data-act="as-toggle" data-id="${esc(x.id)}" role="checkbox" aria-checked="${x.done}" aria-label="${x.done?'Mark as not done':'Mark as done'}: ${esc(x.t)}"><i>${AS_CHECK}</i></button><button type="button" class="as-main" data-act="as-edit" data-id="${esc(x.id)}" aria-label="Edit ${esc(x.t)}"><span class="as-t">${esc(x.t)}</span><span class="as-m">${meta}</span>${x.n?`<span class="as-n">${esc(x.n)}</span>`:''}</button>${x.done?`<span class="as-due is-done">Done${x.dn?' '+fmt(x.dn):''}</span>`:`<span class="as-due is-${w.k}">${w.t}</span>`}</div>`;
}
const asEmpty=(title,sub,cta)=>`<div class="as-empty"><p class="as-empty-t">${title}</p><p class="as-empty-s">${sub}</p>${cta?btn('Add an assignment',{v:'primary',act:'as-open'}):''}</div>`;

/* ---------- render ---------- */
function renderAssignments(){
  if(ui.tab==='home'){if(typeof renderHome==='function')renderHome();asBadge();return}
  const root=$('#view-assignments');if(!root)return;
  const ov=ui.tab==='as-overview';
  $('#as-pane-ov').hidden=!ov;$('#as-pane-tasks').hidden=ov;
  const c=asCounts();
  $('#as-eyebrow').textContent=!c.total?'Nothing added yet':c.over?`${c.over} overdue`:c.today?`${c.today} due today`:c.week?`${c.week} due this week`:c.pending?'Nothing due this week':'All caught up';
  $('#as-kpis').innerHTML=
    kpi('Overdue',c.over,c.over?'text-red-400':'',c.over?'past their due date':'nothing late')+
    kpi('Due today',c.today,c.today?'text-amber-400':'',c.today?'finish these first':'nothing due today')+
    kpi('Next 7 days',c.week,'',c.week?'coming up':'a quiet week')+
    kpi('Done',c.total?`${c.done}/${c.total}`:'—','',c.total?`${Math.round(c.done/c.total*100)}% complete`:'add one to start');
  if(ov)asRenderOv();else asRenderTasks();
  asBadge();
}
function asRenderOv(){
  const pend=AS.items.filter(x=>!x.done).sort(asSort);
  $('#as-week').innerHTML=Array.from({length:7},(_,i)=>{const d=addD(TODAY,i),n=pend.filter(x=>x.d===d).length;
    return`<div class="as-day${i===0?' is-today':''}${n?' has':''}" role="img" aria-label="${fmt(d,{weekday:'long',day:'numeric',month:'long'})}: ${n} due"><span class="as-dw">${fmt(d,{weekday:'short'})}</span><span class="as-dn num">${pd(d).getDate()}</span><span class="as-dc num">${n||''}</span></div>`}).join('');
  $('#as-next').innerHTML=pend.length?pend.slice(0,6).map(asRow).join(''):asEmpty(AS.items.length?'All caught up.':'No assignments yet.',AS.items.length?'Everything is done. Enjoy it.':'Add what is due and it shows up here, soonest first.',!AS.items.length);
  const rows=[...activeSubs().map(s=>({id:s.id,name:s.name,color:s.color})),{id:'',name:'Other',color:'var(--paper-4)'}]
    .map(s=>{const it=AS.items.filter(x=>(asSubj(x.s)?x.s:'')===s.id);return{...s,total:it.length,done:it.filter(x=>x.done).length}}).filter(s=>s.total);
  $('#as-subj').innerHTML=rows.length?rows.map(s=>`<div class="as-sub"><div class="as-sub-h"><span class="as-sub-n"><i class="ex-dot" style="background:${s.color}"></i>${esc(s.name)}</span><span class="num">${s.done}/${s.total}</span></div><div class="as-bar" style="--sc:${s.color}"><i style="--p:${s.done/s.total}"></i></div></div>`).join(''):'<p class="text-sm text-zinc-400">Subjects appear here once you add an assignment.</p>';
}
function asRenderTasks(){
  const chips=[['','All']].concat(activeSubs().filter(s=>AS.items.some(x=>!x.done&&x.s===s.id)).map(s=>[s.id,s.code||s.name]));
  if(AS.items.some(x=>!x.done&&!asSubj(x.s)))chips.push(['_other','Other']);
  if(asUi.filter&&!chips.some(c=>c[0]===asUi.filter))asUi.filter='';
  $('#as-filter').innerHTML=chips.length>2?chips.map(([id,l])=>{const s=asSubj(id);return`<button type="button" data-act="as-filter" data-id="${esc(id)}" aria-pressed="${id===asUi.filter}" class="btn btn-secondary btn-sm">${s?`<i class="ex-dot" style="background:${s.color}"></i>`:''}${esc(l)}</button>`}).join(''):'';
  const f=asUi.filter,pend=AS.items.filter(x=>!x.done&&(!f||(f==='_other'?!asSubj(x.s):x.s===f))).sort(asSort);
  const G=[['Overdue',x=>asDiff(x.d)<0],['Today',x=>asDiff(x.d)===0],['Tomorrow',x=>asDiff(x.d)===1],['This week',x=>{const n=asDiff(x.d);return n>=2&&n<=7}],['Later',x=>asDiff(x.d)>7]];
  let h=G.map(([name,fn])=>{const it=pend.filter(fn);return it.length?`<section class="as-group"><h3 class="as-gh${name==='Overdue'?' is-over':''}">${name}<span class="num">${it.length}</span></h3><div class="flex flex-col gap-2">${it.map(asRow).join('')}</div></section>`:''}).join('');
  if(!pend.length)h=AS.items.length?asEmpty('Nothing pending here.',f?'Nothing left for this subject.':'Everything is done.',false):asEmpty('No assignments yet.','Add what is due, from lab journals to tests. It stays on your list until you tick it off.',true);
  const done=AS.items.filter(x=>x.done&&(!f||(f==='_other'?!asSubj(x.s):x.s===f))).sort((a,b)=>(b.dn||'').localeCompare(a.dn||'')||asSort(b,a));
  if(done.length){
    h+=`<section class="as-group"><h3 class="as-gh is-done"><button type="button" class="as-gh-btn" data-act="as-donetoggle" aria-expanded="${asUi.showDone}">Done<span class="num">${done.length}</span><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="transform:rotate(${asUi.showDone?180:0}deg);transition:transform .5s var(--ease)"><path d="m6 9 6 6 6-6"/></svg></button>${asUi.showDone?btn('Clear done',{act:'as-clear',s:'sm',cls:'ml-auto'}):''}</h3>${asUi.showDone?`<div class="flex flex-col gap-2">${done.map(asRow).join('')}</div>`:''}</section>`}
  $('#as-list').innerHTML=h;
}

/* ---------- add / edit sheet ---------- */
function asModal(){
  const e=asUi.edit?AS.items.find(x=>x.id===asUi.edit):null;if(asUi.edit&&!e)asUi.edit=null;
  const subs=activeSubs(),sel=e?e.s:(asUi.sub&&SUB[asUi.sub]?asUi.sub:(subs[0]?subs[0].id:''));
  asUi.ty=e?e.ty:(asUi.ty||'assignment');
  const due=e?e.d:(asUi.preDate||addD(TODAY,1));asUi.preDate='';
  const chip=(l,d)=>`<button type="button" data-act="as-date" data-d="${d}" class="btn btn-secondary btn-sm">${l}</button>`;
  $('#xmodal').innerHTML=`<div class="flex items-center mb-4"><h2 id="xmodal-title">${e?'Edit assignment':'New assignment'}</h2>${btn('×',{act:'as-close',icon:1,label:'Close',cls:'ml-auto'})}</div>
<div class="flex flex-col gap-4">
<label class="block"><span class="ex-lbl">What is it?</span><input id="as-t" class="${INP}" maxlength="80" placeholder="e.g. Discrete Maths problem set 4" value="${e?esc(e.t):''}" data-enter="as-save" autocomplete="off"></label>
<label class="block"><span class="ex-lbl">Subject</span><select id="as-s" class="${INP} field-select">${subs.map(s=>`<option value="${esc(s.id)}"${s.id===sel?' selected':''}>${esc(s.name)}</option>`).join('')}<option value=""${sel===''?' selected':''}>Other</option></select></label>
<div><span class="ex-lbl" id="as-ty-l">Type</span><div class="ex-catpick" role="group" aria-labelledby="as-ty-l">${AS_TYPES.map(([k,l])=>`<button type="button" data-act="as-ty" data-k="${k}" aria-pressed="${k===asUi.ty}" class="btn btn-secondary btn-sm">${l}</button>`).join('')}</div></div>
<div><span class="ex-lbl" id="as-d-l">Due</span><div class="ex-catpick mb-2" role="group" aria-labelledby="as-d-l">${chip('Today',TODAY)}${chip('Tomorrow',addD(TODAY,1))}${chip('In 3 days',addD(TODAY,3))}${chip('Next week',addD(TODAY,7))}</div><input id="as-d" type="date" class="${INP}" value="${due}" aria-labelledby="as-d-l"></div>
<label class="block"><span class="ex-lbl">Note <span class="text-zinc-400 font-normal">(optional)</span></span><input id="as-n" class="${INP}" maxlength="160" placeholder="e.g. Submit on the portal" value="${e?esc(e.n):''}" data-enter="as-save" autocomplete="off"></label>
<div class="flex gap-2 pt-1">${btn(e?'Save changes':'Add assignment',{act:'as-save',v:'primary',cls:'flex-1'})}${e?btn('Delete',{act:'as-del',v:'danger',data:{id:e.id}}):''}</div></div>`;
  Dlg.open($('#xmodal'),'#as-t');
}

/* ---------- actions ---------- */
Object.assign(A,{
  'as-open'(){asUi.edit=null;asModal()},
  'as-edit'(e){asUi.edit=e.dataset.id;asModal()},
  'as-close'(){Dlg.close()},
  'as-go-tasks'(){setTab('as-tasks')},
  'as-ty'(e){asUi.ty=e.dataset.k;document.querySelectorAll('#xmodal [data-act=as-ty]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.k===asUi.ty)))},
  'as-date'(e){const i=$('#as-d');if(i)i.value=e.dataset.d},
  'as-save'(){
    const title=$('#as-t').value.trim();
    if(!title){toast('Give it a name first',{type:'warning'});$('#as-t').focus();return}
    const d=$('#as-d').value;if(!ISO_RE.test(d)){toast('Pick a due date',{type:'warning'});return}
    const rec={id:asUi.edit||('a'+(AS.nid++)),t:title.slice(0,80),s:$('#as-s').value,d,ty:asUi.ty,n:$('#as-n').value.trim().slice(0,160),done:false,dn:''};
    asUi.sub=rec.s;const wasEdit=!!asUi.edit;
    if(asUi.edit){const i=AS.items.findIndex(x=>x.id===asUi.edit);if(i>-1){rec.done=AS.items[i].done;rec.dn=AS.items[i].dn;AS.items[i]=rec}else AS.items.push(rec);asUi.edit=null}
    else AS.items.push(rec);
    asSave();Dlg.close();if(ui.tab==='home')render();else if(!String(ui.tab).startsWith('as-'))setTab('as-tasks');else renderAssignments();
    toast(wasEdit?'Assignment updated':`Added · due ${asWhen(rec.d).t.toLowerCase()}`,{type:'success'});
  },
  'as-del'(e){
    const i=AS.items.findIndex(x=>x.id===e.dataset.id);if(i<0)return;
    const [x]=AS.items.splice(i,1);asUi.edit=null;asSave();Dlg.close();renderAssignments();
    toast(`Deleted ${x.t}`,{label:'Undo',ms:6000,fn(){AS.items.splice(i,0,x);asSave();renderAssignments()}});
  },
  'as-toggle'(e){
    const x=AS.items.find(y=>y.id===e.dataset.id);if(!x)return;
    x.done=!x.done;x.dn=x.done?TODAY:'';asSave();renderAssignments();
    if(x.done)toast(`Done: ${x.t}`,{type:'success',label:'Undo',ms:4500,fn(){x.done=false;x.dn='';asSave();renderAssignments()}});
  },
  'as-filter'(e){asUi.filter=e.dataset.id;renderAssignments()},
  'as-donetoggle'(){asUi.showDone=!asUi.showDone;renderAssignments()},
  'as-clear'(){
    const gone=AS.items.filter(x=>x.done);if(!gone.length)return;
    AS.items=AS.items.filter(x=>!x.done);asSave();renderAssignments();
    toast(`Cleared ${gone.length} done`,{label:'Undo',ms:6000,fn(){AS.items.push(...gone);asSave();renderAssignments()}});
  }
});

/* ---------- reminders: a card on the home screen, a nudge at the chosen time, Mac extras when installed as an app ---------- */
const AS_BELL='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>';
const asLs=(k,v)=>{try{if(v===undefined)return localStorage.getItem(k)||'';if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){}return''};
const asDue=()=>AS.items.filter(x=>!x.done&&x.d<=TODAY).sort(asSort);
const asTitleOf=items=>{const o=items.filter(x=>x.d<TODAY).length,t=items.length-o;return o&&t?`${o} overdue, ${t} due today`:o?`${o} overdue`:`${t} due today`};
function asRemindCard(){
  const el=$('#as-remind');if(!el)return;
  const items=asDue();
  if(!AS.rm.on||!items.length||asLs('bw_remind_hide')===TODAY){el.hidden=true;el.innerHTML='';el.dataset.k='';return}
  const title=asTitleOf(items),key=title+'|'+items.map(x=>x.id).join();
  if(el.dataset.k===key&&!el.hidden)return;
  el.dataset.k=key;el.hidden=false;
  el.innerHTML=`<div class="as-rm-h"><span class="as-rm-ico">${AS_BELL}</span><div class="min-w-0"><p class="as-rm-eb">Reminder</p><h2 class="as-rm-t">${title}</h2></div><button type="button" class="btn btn-secondary btn-sm as-rm-x" data-act="as-rm-hide" aria-label="Hide this reminder for today">Hide</button></div><div class="flex flex-col gap-2">${items.slice(0,4).map(asRow).join('')}</div>${items.length>4?`<button type="button" class="btn btn-secondary btn-sm self-start" data-act="as-go-tasks">+${items.length-4} more</button>`:''}`;
}
/* Mac app extras (only exist when installed as an app; each one asks once) */
let asDesk=null;
async function asDeskInit(){try{if(window.claude&&typeof window.claude.use==='function')asDesk=await window.claude.use('desktop')}catch(e){}asDeskRefresh()}
const asDeskInstalled=()=>!!(asDesk&&asDesk.notification);
async function asDeskState(n){try{return asDeskInstalled()?await asDesk.permissions.state(n):'none'}catch(e){return'unavailable'}}
async function asDeskRefresh(){
  if(!asDeskInstalled())return;
  const n=asDue().length;
  try{if(AS.rm.on)await asDesk.app.dock.setBadge(n?String(n):'');else await asDesk.app.dock.setBadge('')}catch(e){}
  try{if(await asDeskState('menu-bar')==='granted'){if(AS.rm.on&&n)await asDesk.tray.set({title:`${n} due`,toolTip:'Assignments due today or overdue'});else await asDesk.tray.remove()}}catch(e){}
}
async function asNotify(items){
  if(!asDeskInstalled()||await asDeskState('notifications')!=='granted')return;
  try{await asDesk.notification.show({body:`${asTitleOf(items)}: ${items.slice(0,3).map(x=>x.t).join(', ')}${items.length>3?'…':''}`.slice(0,300)})}catch(e){}
}
function asRemindTick(){
  if(!AS.rm.on||$('#app').hidden)return;
  const n=new Date(),hm=String(n.getHours()).padStart(2,'0')+':'+String(n.getMinutes()).padStart(2,'0');
  if(hm<AS.rm.t||asLs('bw_remind_last')===TODAY)return;
  asLs('bw_remind_last',TODAY);
  const items=asDue();if(!items.length)return;
  asLs('bw_remind_hide',null);asRemindCard();
  toast(`${asTitleOf(items)}: ${items.slice(0,2).map(x=>x.t).join(', ')}${items.length>2?'…':''}`,{type:'warning',label:'Open',ms:9000,fn(){setTab('as-tasks')}});
  asNotify(items);
}
/* calendar file: the one way to get an alert on a phone while the app is closed (own-file and public versions) */
const asIcsEsc=s=>String(s).replace(/\\/g,'\\\\').replace(/;/g,'\;').replace(/,/g,'\\,').replace(/\r?\n/g,'\\n');
const asFold=l=>{const o=[];while(l.length>73){o.push(l.slice(0,73));l=' '+l.slice(73)}o.push(l);return o.join('\r\n')};
function asIcs(){
  const [h,m]=AS.rm.t.split(':').map(Number),pad=n=>String(n).padStart(2,'0'),stamp=new Date().toISOString().replace(/[-:]/g,'').replace(/\.\d+/,'');
  const ev=AS.items.filter(x=>!x.done&&x.d>=TODAY).map(x=>{const day=x.d.replace(/-/g,''),end=Math.min(h*60+m+30,1439),s=asSubj(x.s);
    return['BEGIN:VEVENT',`UID:bw-${x.id}@bunkwise`,`DTSTAMP:${stamp}`,`DTSTART:${day}T${pad(h)}${pad(m)}00`,`DTEND:${day}T${pad(Math.floor(end/60))}${pad(end%60)}00`,`SUMMARY:${asIcsEsc('Due today: '+x.t)}`,`DESCRIPTION:${asIcsEsc((s?s.name:'Other')+' · '+asTypeName(x.ty)+(x.n?' · '+x.n:''))}`,'BEGIN:VALARM','ACTION:DISPLAY',`DESCRIPTION:${asIcsEsc(x.t)}`,'TRIGGER:PT0S','END:VALARM','END:VEVENT'].map(asFold).join('\r\n')});
  return['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Bunk Wise//Assignments//EN','CALSCALE:GREGORIAN',...ev,'END:VCALENDAR'].join('\r\n')+'\r\n';
}
const asRmSummary=()=>AS.rm.on?`Reminders are on, at ${AS.rm.t}.`:'Reminders are off.';
async function asRmSheet(){
  const st=await asDeskState('notifications');let inst='unavailable';try{if(asDesk&&asDesk.install)inst=await asDesk.install.state()}catch(e){}
  const t=AS.rm.t,canIcs=!window.__bw&&typeof saveFile==='function';
  let dev='';
  if(st==='granted')dev=`<p class="as-rm-p"><b>Mac notifications are on.</b> You get an alert at ${t}, and a count in the Dock and menu bar while the app is open.</p>`;
  else if(st==='prompt')dev=`<p class="as-rm-p">Get an alert at ${t} and a count in the Dock and menu bar.</p>${btn('Turn on Mac notifications',{v:'primary',act:'as-rm-mac',cls:'w-full'})}`;
  else if(st==='denied')dev=`<p class="as-rm-p">Notifications are blocked for this app.</p>${btn('Open permissions',{act:'as-rm-perm',cls:'w-full'})}`;
  else if(inst==='available')dev=`<p class="as-rm-p">On a Mac you can get an alert at ${t}, a Dock count and a menu bar count by installing this as an app.</p>${btn('Install as a Mac app',{v:'primary',act:'as-rm-install',cls:'w-full'})}`;
  else dev=`<p class="as-rm-p">Here, the reminder card shows when you open the app${canIcs?'':', and a notice appears at '+t+' if it is open'}. A phone cannot alert you while an app like this is closed.</p>`;
  if(canIcs)dev+=`<p class="as-rm-p">For an alert when the app is closed, add your due dates to the calendar on this device.</p>${btn('Add due dates to my calendar',{act:'as-rm-ics',cls:'w-full'})}`;
  $('#xmodal').innerHTML=`<div class="flex items-center mb-4"><h2 id="xmodal-title">Reminders</h2>${btn('×',{act:'as-close',icon:1,label:'Close',cls:'ml-auto'})}</div>
<div class="flex flex-col gap-4"><label class="as-rm-row"><span class="min-w-0"><b>Remind me about assignments due today</b><span class="as-rm-s">Overdue ones are included.</span></span><input id="as-rm-on" type="checkbox" class="sw" ${AS.rm.on?'checked':''}></label>
<label class="block"><span class="ex-lbl">Remind me at</span><input id="as-rm-t" type="time" class="${INP}" value="${t}"></label>
<div class="as-rm-box">${dev}</div></div>`;
  Dlg.open($('#xmodal'),'#as-rm-t');
  const on=$('#as-rm-on'),tm=$('#as-rm-t');
  on.addEventListener('change',()=>{AS.rm.on=on.checked;asSave();asRemindCard();asDeskRefresh()});
  tm.addEventListener('change',()=>{if(/^([01]\d|2[0-3]):[0-5]\d$/.test(tm.value)){AS.rm.t=tm.value;asLs('bw_remind_last',null);asSave()}});
}
Object.assign(A,{
  'as-rm-open'(){const was=!!Dlg.cur;if(was)Dlg.close();setTimeout(asRmSheet,was?380:0)},
  'as-rm-hide'(){asLs('bw_remind_hide',TODAY);const el=$('#as-remind');if(el){el.hidden=true;el.dataset.k=''}},
  async 'as-rm-mac'(){
    try{await asDesk.notification.show({body:'Reminders are on. Assignments due today will show here.'});if(await asDeskState('menu-bar')!=='granted')await asDesk.tray.set({title:'Bunk Wise'})}
    catch(e){toast('Notifications are off for this app. Use Open permissions to change that.',{type:'warning'})}
    await asDeskRefresh();asRmSheet()
  },
  async 'as-rm-perm'(){try{await asDesk.permissions.manage()}catch(e){}asRmSheet()},
  async 'as-rm-install'(){try{await asDesk.install.request()}catch(e){}},
  async 'as-rm-ics'(){
    const n=AS.items.filter(x=>!x.done&&x.d>=TODAY).length;
    if(!n){toast('Nothing upcoming to add yet',{type:'warning'});return}
    if(await saveFile('Assignments_due.ics',new Blob([asIcs()],{type:'text/calendar'})))toast(`${n} due date${n>1?'s':''} ready for your calendar`,{type:'success'});
  }
});
asDeskInit();asRemindTick();setInterval(asRemindTick,30000);
document.addEventListener('visibilitychange',()=>{if(!document.hidden)asRemindTick()});
asBadge();
if(String(ui.tab).startsWith('as-')&&!$('#app').hidden)renderAssignments();
</script>'''
t = rep(t, '</body>', SCRIPT + '</body>', label='as script')

# ---- A5. backups, restore, reset and the welcome copy know about assignments ----
t = rep(t, "expenses:JSON.parse(localStorage.getItem('bw_expenses')||'null')};",
        "expenses:JSON.parse(localStorage.getItem('bw_expenses')||'null'),assignments:JSON.parse(localStorage.getItem('bw_assignments')||'null')};", label='as backup')
t = rep(t, "if(o.expenses&&typeof exClean==='function'){const ex=exClean(o.expenses);if(ex)localStorage.setItem('bw_expenses',JSON.stringify(ex))}",
        "if(o.expenses&&typeof exClean==='function'){const ex=exClean(o.expenses);if(ex)localStorage.setItem('bw_expenses',JSON.stringify(ex))}if(o.assignments&&typeof asClean==='function'){const as=asClean(o.assignments);if(as)localStorage.setItem('bw_assignments',JSON.stringify(as))}", label='as restore')
t = rep(t, "'ho_last_extra','bw_expenses'", "'ho_last_extra','bw_expenses','bw_assignments'", label='as reset')
t = rep(t, '<b>Expenses</b><span>Note what you spend each month and see it against a budget.</span>',
        '<b>Expenses and assignments</b><span>Note what you spend each month, and keep track of what is due and when.</span>', label='as welcome')

# Settings: a Reminders row above the introduction section
t = rep(t, '<section class="flex flex-col gap-2 border-t border-zinc-800 pt-5"><div class="text-xs font-medium text-zinc-300">Introduction</div>',
        '<section class="flex flex-col gap-2"><div class="text-xs font-medium text-zinc-300">Reminders</div><p class="text-sm text-zinc-300">${asRmSummary()}</p>${btn(\'Assignment reminders\',{act:\'as-rm-open\'})}</section>\n<section class="flex flex-col gap-2 border-t border-zinc-800 pt-5"><div class="text-xs font-medium text-zinc-300">Introduction</div>', label='as settings row')

# the in-app build lists the permissions its Mac-app features use
if globals().get('CLAUDE'):
    t = rep(t, '<title>Bunk Wise</title>', '<title>Bunk Wise</title><script type="application/json" id="claude-artifacts-manifest">{"permissions":["notifications","menu-bar"]}</script>', label='as manifest')

# ---- A6. styles ----
CSS = CSS.replace('</style>', r'''
/* ===== assignments ===== */
html[data-sec=assignments] #greet-wrap,html[data-sec=assignments] #warning-banner-container{display:none}
html[data-view-mode=mobile] #view-assignments{order:3;padding-top:12px;padding-bottom:20px;gap:12px}
.sec-sw{grid-template-columns:repeat(3,1fr)!important}
html[data-view-mode=mobile] .sec-sw button{padding:0 6px;font-size:14px;gap:0}
html[data-view-mode=mobile] .sec-sw button svg{display:none}
.sec-sw button{position:relative}
.sec-sw button[data-n]::after{content:attr(data-n);position:absolute;top:-5px;right:-2px;box-shadow:0 0 0 2px var(--paper-2);min-width:17px;height:17px;padding:0 4px;border-radius:9px;background:var(--ho-bad);color:#fff;font:700 10.5px/17px var(--display,inherit);text-align:center}
.as-top{display:flex;align-items:flex-end;justify-content:space-between;gap:16px}
.as-top h2{font-family:var(--display,inherit);font-weight:800;font-size:clamp(2rem,5.4vw,3.2rem);letter-spacing:-.05em;line-height:1;margin:0}
.as-eyebrow{display:inline-flex;margin:0 0 12px;padding:6px 12px;border-radius:999px;font:600 10.5px/1 var(--display,inherit);letter-spacing:.2em;text-transform:uppercase;color:var(--ink-3);background:var(--shell);box-shadow:inset 0 0 0 1px var(--hair,rgba(0,0,0,.08))}
.as-week{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px}
.as-day{display:flex;flex-direction:column;align-items:center;gap:2px;padding:12px 4px 10px;border-radius:16px;background:var(--tint,var(--paper-3));min-width:0}
.as-dw{font-size:12px;font-weight:600;color:var(--ink-3);letter-spacing:.04em;text-transform:uppercase}
.as-dn{font:700 1.35rem/1.2 var(--display,inherit);letter-spacing:-.03em}
.as-dc{min-height:20px;min-width:20px;padding:0 6px;border-radius:10px;font:700 12px/20px var(--display,inherit);text-align:center}
.as-day.has .as-dc{background:var(--ink);color:var(--paper)}
.as-day.is-today{background:var(--ink);color:var(--paper)}
.as-day.is-today .as-dw{color:var(--on-field-soft,rgba(255,255,255,.7))}
.as-day.is-today.has .as-dc{background:var(--paper);color:var(--ink)}
.as-row{display:flex;align-items:center;gap:6px;padding:6px 14px 6px 6px;border-radius:20px;background:var(--tint,var(--paper-3));transition:background .5s var(--ease,ease),transform .5s var(--ease,ease)}
.as-check{display:grid;place-items:center;flex:none;width:48px;height:48px;border-radius:50%}
.as-check i{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;box-shadow:inset 0 0 0 2px var(--ink-3);color:transparent;transition:background .4s var(--ease,ease),box-shadow .4s var(--ease,ease),transform .5s var(--ease,ease),color .3s}
.as-check:hover i{box-shadow:inset 0 0 0 2px var(--ink);transform:scale(1.06)}
.as-row.is-done .as-check i{background:var(--ink);box-shadow:none;color:var(--paper);animation:as-pop .55s var(--ease,ease)}
html .as-check svg[stroke-width]{stroke-width:2.4}
@keyframes as-pop{0%{transform:scale(.7)}60%{transform:scale(1.14)}100%{transform:scale(1)}}
.as-main{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px;padding:8px 6px;text-align:left}
.as-t{font-weight:600;font-size:1rem;line-height:1.25;letter-spacing:-.01em;overflow-wrap:anywhere}
.as-m{display:flex;align-items:center;gap:6px;font-size:13.5px;color:var(--ink-3);min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.as-m .ex-dot{flex:none}
.as-n{font-size:13.5px;color:var(--ink-3);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.as-day.is-today::after,.as-due.is-today::after{content:none!important;display:none!important}
.as-day,.as-due{position:static}
.as-row.is-done .as-t{text-decoration:line-through;text-decoration-thickness:1.5px;opacity:.55}
.as-row.is-done .as-m{opacity:.6}
.as-due{flex:none;padding:6px 12px;border-radius:999px;font:600 13px/1 var(--display,inherit);white-space:nowrap;background:color-mix(in oklab,var(--ink) 9%,transparent);color:var(--ink)}
.as-due.is-over{background:color-mix(in oklab,var(--ho-bad) 16%,transparent);color:var(--tx-bad)}
.as-due.is-today{background:color-mix(in oklab,var(--ho-warn) 22%,transparent);color:var(--tx-warn)}
.as-due.is-done{background:transparent;color:var(--ink-3);padding-right:0}
.as-group{display:flex;flex-direction:column;gap:12px}
.as-gh{display:flex;align-items:center;gap:10px;margin:0;font:700 .78rem/1 var(--display,inherit);letter-spacing:.16em;text-transform:uppercase;color:var(--ink-3)}
.as-gh .num{padding:3px 8px;border-radius:999px;background:var(--shell);font-size:.72rem;letter-spacing:0}
.as-gh.is-over{color:var(--tx-bad)}
.as-gh-btn{display:inline-flex;align-items:center;gap:10px;padding:6px 0;font:inherit;letter-spacing:inherit;text-transform:inherit;color:inherit;min-height:44px}
.as-chips{display:flex;gap:8px;overflow-x:auto;padding:4px 2px;margin:0 -2px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.as-chips::-webkit-scrollbar{display:none}
.as-chips .btn{flex:none}
.as-sub{display:flex;flex-direction:column;gap:8px}
.as-sub-h{display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:15px}
.as-sub-n{display:flex;align-items:center;gap:8px;min-width:0;font-weight:600}
.as-bar{height:8px;border-radius:999px;background:var(--hair,rgba(0,0,0,.1));overflow:hidden}
.as-bar i{display:block;height:100%;border-radius:999px;background:var(--sc,var(--ink));transform-origin:left;transform:scaleX(var(--p,0));transition:transform .9s var(--ease,ease)}
.as-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:34px 12px}
.as-empty-t{font:800 1.5rem/1.1 var(--display,inherit);letter-spacing:-.04em;margin:0}
.as-empty-s{max-width:34ch;color:var(--ink-3);margin:0 0 12px}
select.field-select{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='%2306525c' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E")!important;background-repeat:no-repeat!important;background-position:right 14px center!important;background-size:16px!important;padding-right:42px}
html[data-theme=dark] select.field-select{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='%23a9cbcd' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E")!important}
#as-remind{display:none}
html[data-tab=log] #as-remind:not([hidden]){display:flex;flex-direction:column;gap:14px;width:calc(100% - 2*var(--gut,20px));max-width:1680px;margin:18px auto 0;padding:22px;border-radius:26px;background:var(--paper-2);
  box-shadow:var(--hi,none),0 0 0 var(--ring,6px) var(--shell,transparent),0 0 0 calc(var(--ring,6px) + 1px) var(--hair,transparent),var(--lift,none)}
html[data-view-mode=mobile] #as-remind{order:2;margin-top:8px}
.as-rm-h{display:flex;align-items:center;gap:14px}
.as-rm-ico{display:grid;place-items:center;flex:none;width:48px;height:48px;border-radius:16px;background:var(--ink);color:var(--paper)}
.as-rm-eb{margin:0 0 4px;font:600 10.5px/1 var(--display,inherit);letter-spacing:.2em;text-transform:uppercase;color:var(--ink-3)}
.as-rm-t{margin:0;font:800 1.45rem/1.1 var(--display,inherit);letter-spacing:-.04em}
.as-rm-x{margin-left:auto;flex:none}
.as-top-r{display:flex;align-items:center;gap:10px;flex:none}
.as-rm-row{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 16px;border-radius:18px;background:var(--tint,var(--paper-3));cursor:pointer}
.as-rm-s{display:block;margin-top:2px;font-size:13.5px;color:var(--ink-3)}
.as-rm-box{display:flex;flex-direction:column;gap:12px;padding:16px;border-radius:18px;background:var(--shell,transparent);box-shadow:inset 0 0 0 1px var(--hair,rgba(0,0,0,.08))}
.as-rm-p{margin:0;font-size:15px;line-height:1.45;color:var(--ink-2)}
@media (max-width:520px){.as-due{padding:6px 10px;font-size:12.5px}.as-day{padding:10px 2px 8px}.as-dn{font-size:1.15rem}.as-week{gap:6px}}
@media (prefers-reduced-motion:reduce){.as-row.is-done .as-check i{animation:none}.as-bar i{transition:none}}
</style>''', 1)

# ---- A7. link / account-sync pieces that only exist in the public and in-app builds ----
if PUBLIC:
    t = rep(t, "This sets up attendance. Expenses need no setup.", "This sets up attendance. Expenses and assignments need no setup.", label='as setup copy')
    t = rep(t, "expenses:(typeof EX!=='undefined'?EX:null)});", "expenses:(typeof EX!=='undefined'?EX:null),assignments:(typeof AS!=='undefined'?AS:null)});", label='as link out')
    t = rep(t, "applyExIn(o.expenses);\n  toast('Data loaded.", "applyExIn(o.expenses);if(o.assignments)try{localStorage.setItem('bw_assignments',JSON.stringify(o.assignments))}catch(e){}\n  toast('Data loaded.", label='as link in')
    t = rep(t, "incoming={c,l:o.logs||{},x:o.expenses}}", "incoming={c,l:o.logs||{},x:o.expenses,a:o.assignments}}", label='as boot in')
    t = rep(t, "applyExIn(incoming.x);return showApp()", "applyExIn(incoming.x);if(incoming.a)try{localStorage.setItem('bw_assignments',JSON.stringify(incoming.a))}catch(e){}return showApp()", label='as boot apply')
