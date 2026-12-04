# Run by build_v5.py (exec) when building the public version. Works on the globals `t` (page) and `CSS`.

def cut(s, start, end, new, label):
    i = s.find(start)
    j = s.find(end, i)
    if i < 0 or j < 0 or s.count(start) != 1:
        sys.exit(f'FAIL cut [{label}]')
    return s[:i] + new + s[j + len(end):]

# ---- P1. new visitors see the welcome; page has a description for sharing/search ----
t = rep(t, '<script>try{if(!localStorage.getItem("bunkwise_onboarded"))localStorage.setItem("bunkwise_onboarded","true")}catch(e){}</script>', '', label='p onboarded')
t = rep(t, '<title>Bunk Wise</title>', '<title>Bunk Wise</title><meta name="description" content="Track your class attendance and see how many classes you can still miss. Free, no account, works on your phone.">', label='p desc')

# ---- P2. no personal timetable inside: a new device starts at setup ----
t = cut(t, '/* ---------- preset: removed', '/* ---------- boot ---------- */', '/*@@FUNCS@@*/\n/* ---------- boot ---------- */', 'p preset')
t = rep(t, "history.replaceState(null,'',location.pathname+location.search);return seedPreset();", "history.replaceState(null,'',location.pathname+location.search);", label='p seed call')

# ---- P3. setup screen: step-by-step wizard first, "I already use Bunk Wise" second, AI routes tucked away ----
t = rep(t, "hd('Set up your semester','Enter your timetable once. Everything is stored on this device.')+`<div class=\"flex flex-col gap-3\">${opt('json','Import AI JSON','Paste structured JSON from any AI assistant or a previous backup.')}${opt('api','AI auto-extract via API','Upload timetable and calendar images or PDFs. Uses your own Gemini or OpenAI key.')}${opt('wiz','Manual setup wizard','Dates, subjects, weekly timetable and holidays in four steps.')}</div>`;",
    "hd('Set up your semester','About five minutes, once. Keep your timetable and holiday list nearby. Everything stays on this device.')+`<div class=\"flex flex-col gap-3\">${opt('wiz','Set up step by step','Semester dates, subjects, weekly timetable and holidays, in four short steps. This sets up attendance. Expenses need no setup.')}${opt('restore','I already use Bunk Wise','Bring your data over from another phone or computer, or from a backup file.')}</div><details class=\"onb-more mt-6\"><summary class=\"cursor-pointer text-sm text-zinc-400 py-2\">Other ways to set up, if you use AI tools</summary><div class=\"flex flex-col gap-3 mt-2\">${opt('json','Paste timetable JSON','From ChatGPT, Gemini or Claude, using the prompt we give you.')}${opt('api','Read my timetable from photos','Needs your own Gemini or OpenAI API key. Your photos are sent to that company.')}</div></details>`;",
    label='p choose')

RESTORE = r'''  else if(ob.mode==='restore'){
    h=hd('Bring your data over','Copies your timetable, attendance and expenses onto this device. Use the way that suits you.')+`<p class="ios-note text-sm text-zinc-400 mb-2">On iPhone: add Bunk Wise to your Home Screen first (Share, then Add to Home Screen), open it from there, and then come back to this screen. Safari and the Home Screen app keep separate data.</p>
<section class="mv-way"><h3 class="mv-h">With a backup file</h3><ol class="mv-steps"><li>On your old device: Settings, then Save backup.</li><li>Get the file onto this device: WhatsApp it to yourself, email it, or use Google Drive or AirDrop. Save it.</li><li>Tap below and pick the file. Its name starts with Attendance_Backup.</li></ol><label class="${BTN} w-full cursor-pointer">Choose backup file<input id="ob-file" type="file" accept=".json,application/json,text/plain" hidden></label></section>
<section class="mv-way"><h3 class="mv-h">With a link</h3><ol class="mv-steps"><li>On your old device: Settings, then Move to another device, then Create link.</li><li>Send the link to yourself.</li><li>Copy it and paste it here.</li></ol><textarea id="ob-link" rows="3" spellcheck="false" autocapitalize="off" autocorrect="off" class="${INP} field-area num" placeholder="Paste the link here" aria-label="Paste the link here">${esc(ob.link||'')}</textarea><button data-act="ob-link-go" class="${BTN} w-full mt-2">Load from link</button></section>${errBox()}
<div class="flex gap-2 mt-6">${back()}</div>`;
  }
  else if(ob.mode==='wiz')h=renderWiz();'''
t = rep(t, "  else if(ob.mode==='wiz')h=renderWiz();", RESTORE, label='p restore screen')

# every new setup screen starts at the top, not where the Next button was
t = rep(t, "function renderOnb(){\n  const c=$('#onb-card');let h='';",
    "function renderOnb(){\n  const c=$('#onb-card');let h='';{const k=ob.mode+'/'+(ob.mode==='wiz'&&wz?wz.step:'');if(renderOnb.k!==k){renderOnb.k=k;requestAnimationFrame(()=>{const o=$('#onb');if(o)o.scrollTop=0;window.scrollTo(0,0)})}}",
    label='p scroll top')

# ---- P4. wizard: plainer steps, name carried over from the welcome, holidays can span several days ----
t = rep(t, "const newWz=()=>({step:1,name:'',", "const newWz=()=>({step:1,name:(()=>{try{return localStorage.getItem('bunkwise_user_name')||''}catch(e){return''}})(),", label='p wz name')
t = rep(t, "hd('Semester','Dates and the attendance percentage you need to maintain.')",
    "hd('Semester','When this term starts and ends, and the attendance you have to keep. Most colleges ask for 75%.')", label='p wz1')
t = rep(t, "hd('Subjects','Add between 3 and 12 subjects. Names are enough; a code is optional.')",
    "hd('Subjects','Add every subject that takes attendance, 3 to 12 of them. A short code like DS is optional and is shown in the timetable.')", label='p wz2')
t = rep(t, "hd('Weekly timetable','Add one entry per period, in order. A subject with two periods in a day is added twice.')",
    "hd('Weekly timetable','For each day, add its lectures in order. If a subject has two lectures on a day, add it twice.')", label='p wz3')
t = rep(t, "hd('Holidays','Dates with no classes. Skip this and add them later on the review screen.')",
    "hd('Holidays','Days with no classes: festivals, breaks, exam weeks. For a break of several days, fill in both dates. You can skip this and add them on the next screen.')", label='p wz4')
t = rep(t, '<input id="${pre}-hd" type="date" ${mn} class="${INP} field-date" aria-label="Holiday date">',
    '<label class="hol-l"><span>From</span><input id="${pre}-hd" type="date" ${mn} class="${INP} field-date"></label><label class="hol-l"><span>To (if more than one day)</span><input id="${pre}-ht" type="date" ${mn} class="${INP} field-date"></label>',
    label='p hol inputs')
t = rep(t, "  if(!list.some(h=>h.date===dEl.value))list.push({date:dEl.value,name:nEl.value.trim()||'Holiday'});",
    "  {const tEl=$('#'+pre+'-ht'),a=dEl.value,b=tEl&&tEl.value>a?tEl.value:a,nm=nEl.value.trim()||'Holiday';for(let d=a,n=0;d<=b&&n<60;d=addD(d,1),n++)if(!list.some(h=>h.date===d))list.push({date:d,name:nm})}",
    label='p hol range')

# ---- P5. after setup: say plainly where the data lives, offer a first backup ----
t = rep(t, "setConfig(ob.draft);if(!logs||ob.mode==='review')logs=logs||{};save();showApp();",
    "setConfig(ob.draft);if(!logs||ob.mode==='review')logs=logs||{};if(ob.past!==''&&ob.draft.semester.startDate<TODAY){for(let d=ob.draft.semester.startDate,n=0;d<TODAY&&n<400;d=addD(d,1),n++)classesOn(d).forEach(c=>{const L=logs[d]=logs[d]||{};if(!L[c.i])L[c.i]='P'})}save();try{localStorage.setItem(\'bw_backup_nag\',new Date().toISOString())}catch(e){}showApp();setTimeout(openSafeNote,1200);", label='p launch note')
t = rep(t, "${holEditor(d.holidays,'rv')}${errBox()}", "${holEditor(d.holidays,'rv')}${pastBox(d)}${errBox()}", label='p past box')
t = rep(t, "'open-settings':openSettings,", "'open-settings':openSettings,'rv-past'(e){ob.past=e.dataset.v;renderOnb()},", label='p past act')

# ---- P6. links carry expenses too; loading from a link or file never needs an existing setup ----
t = rep(t, "confirm('Load the shared schedule? It will replace the schedule on this device.'))incoming={c,l:o.logs||{}}}",
    "confirm('Load the data from this link? It replaces the timetable, attendance and expenses on this device.'))incoming={c,l:o.logs||{},x:o.expenses}}", label='p boot confirm')
t = rep(t, "if(incoming){logs=cleanLogs(incoming.l);setConfig(incoming.c);save();return showApp()}",
    "if(incoming){logs=cleanLogs(incoming.l);setConfig(incoming.c);save();applyExIn(incoming.x);return showApp()}", label='p boot apply')
t = rep(t, "    if(!confirm('Replace the current schedule and attendance logs with this backup?'))return;",
    "    if(localStorage.getItem(K.cfg)&&!confirm('Replace the timetable, attendance and expenses on this device with this backup?'))return;", label='p restore confirm')
t = rep(t, "if(t.id==='import-file'&&t.files[0]){restoreFile(t.files[0]);t.value=''}",
    "if((t.id==='import-file'||t.id==='ob-file')&&t.files[0]){restoreFile(t.files[0]);t.value=''}", label='p file listener')
t = cut(t, "'create-sync-link'(){const u=", "$('#share-url').select()},",
    "'create-sync-link'(){const u=location.href.split('#')[0]+'#sync='+await enc({config:cleanCfg(),logs,expenses:(typeof EX!=='undefined'?EX:null)});$('#share-url').value=u;$('#share-out').hidden=false;"
    "$('#share-note').textContent=location.protocol==='file:'?'This copy of Bunk Wise is a file on this computer, not a website, so the link only opens here. Use a backup file instead.':"
    "`This link holds a full copy of your data (${u.length.toLocaleString()} characters). Send it only to yourself.${u.length>6000?' Some chat apps cut very long links. If it does not load, use a backup file instead.':''}`;$('#share-url').select()},",
    'p sync link')
t = rep(t, "function doReset(){[K.cfg,K.log,LAYOUT_KEY,'ho_last_extra','bw_expenses']", "function doReset(){[K.cfg,K.log,LAYOUT_KEY,'ho_last_extra','bw_expenses','bw_last_backup','bw_backup_nag']", label='p reset keys')

# ---- P7. Settings: one clear "Backup and other devices" section ----
SETTINGS_BACKUP = r'''<section class="flex flex-col gap-2"><div class="text-xs font-medium text-zinc-300">Backup and other devices</div><p class="text-sm text-zinc-300">Your data is saved on this device only. ${lastBackupText()}</p><p class="ios-note text-xs text-zinc-400">On iPhone, add Bunk Wise to your Home Screen: tap Share, then Add to Home Screen. Safari can wipe a website's saved data if you don't open it for 7 days. The Home Screen app keeps it.</p>
${btn(IOS?'Save backup (.json)':'Download backup (.json)',{v:'primary',act:'download-backup'})}
${btn('Move to another device',{act:'open-move'})}
<div class="text-xs font-medium text-zinc-300 mt-3">Restore</div>
<label id="drop-restore" class="rounded-xl border border-dashed border-zinc-700 p-5 text-center text-sm text-zinc-300 hover:bg-zinc-800 motion-safe:transition-colors cursor-pointer block">Choose a backup file (.json), or drop it here<input id="import-file" type="file" accept=".json,application/json,text/plain" hidden></label>
<textarea id="set-link" rows="2" spellcheck="false" autocapitalize="off" autocorrect="off" class="${INP} field-area num" placeholder="Or paste a Bunk Wise link" aria-label="Paste a Bunk Wise link"></textarea>${btn('Load from link',{act:'set-link-go'})}</section>
'''
t = cut(t, '<section class="flex flex-col gap-2"><div class="text-xs font-medium text-zinc-300">Backup</div>',
        '<section class="flex flex-col gap-2 border-t border-zinc-800 pt-5"><div class="text-xs font-medium text-zinc-300">Introduction</div>',
        SETTINGS_BACKUP + '<section class="flex flex-col gap-2 border-t border-zinc-800 pt-5"><div class="text-xs font-medium text-zinc-300">Introduction</div>',
        'p settings backup')
t = rep(t, "function openSettings(){", "function openSettings(keep){", label='p settings sig')
t = rep(t, "  Dlg.open($('#drawer'));\n}\nconst closeSettings", "  if(keep!==true)Dlg.open($('#drawer'));else $('#drawer').scrollTop=0;\n}\nconst closeSettings", label='p settings keep')
t = rep(t, "'open-settings':openSettings,",
    "'open-settings':openSettings,'open-move':openMove,'settings-home'(){openSettings(true)},'safe-backup'(){Dlg.close();A['download-backup']()},"
    "async 'ob-link-go'(){ob.link=($('#ob-link').value||'').trim();ob.err='';try{await loadFromLink(ob.link)}catch(x){ob.err='That link could not be read. It may have been cut off when it was copied. Copy the whole link again, or use a backup file.';console.warn(x);renderOnb()}},"
    "async 'set-link-go'(){try{await loadFromLink(($('#set-link').value||'').trim())}catch(x){console.warn(x);toast('Could not read that link. Copy the whole link again, or use a backup file.')}},"
    "async 'share-sync-link'(){const v=$('#share-url').value;if(navigator.share){try{await navigator.share({title:'Bunk Wise data',text:'Open Bunk Wise on your other device and paste this link.',url:v});return}catch(e){if(e&&e.name==='AbortError')return}}A['copy-sync-link']()},",
    label='p actions')

# ---- P8. backup reminder once a week when the last backup is old ----
t = rep(t, "sim={on:false,b:{}};$('#sim-toggle').checked=false;setTab('log');\n}",
    "sim={on:false,b:{}};$('#sim-toggle').checked=false;setTab('log');setTimeout(backupNag,3000);\n}", label='p nag hook')

FUNCS = r'''/* ---------- moving data between devices ---------- */
function pastBox(d){const s=d.semester.startDate;if(!(s<TODAY))return'';const n=Math.round((pd(TODAY)-pd(s))/864e5),P=ob.past!=='';
  return`<h3 class="text-sm font-semibold mt-6 mb-2">Classes before today</h3><p class="text-sm text-zinc-400 mb-2">This term started ${n} day${n===1?'':'s'} ago. What should happen to the classes already held?</p><div class="flex flex-col gap-2"><button data-act="rv-past" data-v="P" aria-pressed="${P}" class="${BTN2} rv-past">Count them as attended. I'll mark the ones I missed.</button><button data-act="rv-past" data-v="" aria-pressed="${!P}" class="${BTN2} rv-past">Leave them blank. Until I fill them in, they count as missed.</button></div>`}
function applyExIn(x){if(!x||typeof x!=='object'||!Array.isArray(x.items))return;let c=x;if(typeof exClean==='function'){c=exClean(x);if(!c)return;if(typeof EX!=='undefined')EX=c}try{localStorage.setItem('bw_expenses',JSON.stringify(c))}catch(e){}}
async function loadFromLink(v){
  const i=v.indexOf('#sync=');if(i<0)throw new Error('a Bunk Wise link contains #sync=');
  const o=await dec(v.slice(i+6).trim()),c=normalize(o);
  if(localStorage.getItem(K.cfg)&&!confirm('Replace the timetable, attendance and expenses on this device with the data from this link?'))return false;
  localStorage.setItem(K.cfg,JSON.stringify(c));localStorage.setItem(K.log,JSON.stringify(cleanLogs(o.logs||{})));applyExIn(o.expenses);
  toast('Data loaded. Reloading…');setTimeout(()=>location.replace(location.pathname+location.search),700);return true}
const lastBackupText=()=>{let s='';try{s=localStorage.getItem('bw_last_backup')||''}catch(e){}if(!s)return'You have not saved a backup yet.';const d=Math.floor((Date.now()-new Date(s))/864e5);return'Last backup: '+(d<1?'today':d===1?'yesterday':d+' days ago')+'.'};
function backupNag(){try{if(!config||noneLogged()||Dlg.cur)return;const last=localStorage.getItem('bw_last_backup'),nag=localStorage.getItem('bw_backup_nag'),now=Date.now(),day=864e5;
  if(last&&now-new Date(last)<14*day)return;if(nag&&now-new Date(nag)<7*day)return;localStorage.setItem('bw_backup_nag',new Date().toISOString());
  toast(last?'Your last backup was '+Math.floor((now-new Date(last))/day)+' days ago.':'You have not saved a backup yet.',{type:'info',label:'Back up now',ms:9000,fn(){A['download-backup']()}})}catch(e){}}
function openSafeNote(){
  $('#xmodal').innerHTML=`<h2 id="xmodal-title" class="mb-3">You're set up.</h2><p class="text-sm text-zinc-300">Your timetable and attendance are saved on this device only. There's no account, nothing is kept online, and nobody else can see them.</p><p class="text-sm text-zinc-300 mt-3">To use Bunk Wise on another phone or computer, or to stay safe if this one is lost, save a backup now and then. <b>Settings, then Move to another device</b> walks you through it.</p><p class="ios-note text-sm text-zinc-300 mt-3">On iPhone, also add Bunk Wise to your Home Screen (Share, then Add to Home Screen). Safari can clear data from websites you haven't opened for 7 days.</p><div class="flex flex-col gap-2 mt-5">${btn(IOS?'Save a backup now':'Download a backup now',{v:'primary',act:'safe-backup'})}${btn('Later',{act:'close-dialog'})}</div>`;
  Dlg.open($('#xmodal'));
}
function openMove(){
  const save=IOS?'Save backup':'Download backup';
  $('#drawer').innerHTML=`<div class="mv-head flex items-center gap-2 mb-4">${btn('‹',{act:'settings-home',icon:1,label:'Back to settings'})}<h2 id="drawer-title">Another device</h2>${btn('×',{act:'close-settings',icon:1,label:'Close',cls:'ml-auto'})}</div>
<p class="text-sm text-zinc-300">Your data lives only on this device. To carry on somewhere else, copy it across in one of these two ways. Both copy your timetable, attendance and expenses.</p>
<p class="ios-note text-sm text-zinc-300 mt-3">On a new iPhone, add Bunk Wise to the Home Screen first and open it from there before you load your data. Safari and the Home Screen app keep separate data.</p>
<section class="mv-way"><h3 class="mv-h">1. Send yourself a link <span class="mv-tag">quickest</span></h3><ol class="mv-steps"><li>Tap <b>Create link</b>, then <b>Share</b> or <b>Copy</b>.</li><li>Send it to yourself, for example on WhatsApp or by email.</li><li>On the new device, open Bunk Wise, choose <b>I already use Bunk Wise</b> and paste the link.</li></ol>${btn('Create link',{v:'primary',act:'create-sync-link',cls:'w-full'})}
<div id="share-out" hidden class="flex flex-col gap-2 mt-2"><input id="share-url" readonly class="${INP} num" aria-label="Link to your data"><div class="grid grid-cols-2 gap-2">${btn('Share',{act:'share-sync-link'})}${btn('Copy',{act:'copy-sync-link'})}</div><p id="share-note" class="text-xs text-zinc-400"></p></div></section>
<section class="mv-way"><h3 class="mv-h">2. Send yourself a backup file</h3><ol class="mv-steps"><li>Tap <b>${save}</b>.${IOS?' Choose Save to Files, or send it straight to yourself.':''}</li><li>Get the file onto the new device: WhatsApp it to yourself, email it, or use Google Drive or AirDrop. Save it there.</li><li>On the new device, open Bunk Wise, choose <b>I already use Bunk Wise</b>, then <b>Choose backup file</b>.</li></ol>${btn(save,{act:'download-backup',cls:'w-full'})}</section>
<p class="text-sm text-zinc-300 mt-5">After you move, each device keeps its own copy. Changes on one don't show up on the other, so log on one device, and move again if you switch.</p>
<p class="text-xs text-zinc-400 mt-3">If the new device already has a timetable set up, open its Settings and use Restore instead.</p>`;
  $('#drawer').scrollTop=0;const h=$('#drawer-title');if(h){h.tabIndex=-1;h.focus({preventScroll:true})}
}
'''
t = rep(t, '/*@@FUNCS@@*/', FUNCS, label='p funcs')

# ---- P9. welcome, last step: for someone who hasn't set up yet, point at the setup instead of "You are set" ----
t = rep(t, "var S=[function(){",
    "function NEWU(n){return '<h2 id=\"bwl-t\">'+(n?'Next, your timetable, '+esc(n)+'.':'Next, your timetable.')+'</h2><p class=\"sub\">You enter it once. It takes about five minutes.</p><div class=\"feat\"><div class=\"tip\"><em>1</em><span>Keep your timetable and your college holiday list nearby.</span></div><div class=\"tip\"><em>2</em><span>After that, mark each class present or absent. It takes a few seconds a day.</span></div><div class=\"tip\"><em>3</em><span>Your data stays on this device. Settings shows you how to back it up or move it to a new phone.</span></div></div><div class=\"act\"><button class=\"btn2 gh\" data-p type=\"button\">Back</button><button class=\"btn2 pri\" data-d type=\"button\">Set up my timetable</button></div>'}\nvar S=[function(){",
    label='p newu')
t = rep(t, "function(){var n=getName();return '<h2 id=\"bwl-t\">'+",
    "function(){var n=getName();if(!(typeof config!=='undefined'&&config))return NEWU(n);return '<h2 id=\"bwl-t\">'+", label='p step3')

# ---- P11. hosted web app: install manifest + offline service worker (only runs on https / localhost) ----
if not globals().get('CLAUDE'):
  t = rep(t, '<title>Bunk Wise</title>', '<title>Bunk Wise</title><link rel="manifest" href="manifest.webmanifest">', label='p manifest')
  t = rep(t, '</body>', '<script>try{if("serviceWorker" in navigator&&(location.protocol==="https:"||location.hostname==="localhost"))navigator.serviceWorker.register("sw.js").catch(function(){})}catch(e){}</script></body>', label='p sw')

# ---- P10. styles for the new pieces ----
CSS = CSS.replace('</style>', r'''
/* ===== public build: setup and moving between devices ===== */
.mv-way{margin-top:18px;padding:16px;background:var(--paper-2)}
#drawer .mv-way{background:var(--paper-2)}
html[data-theme=dark] #drawer .mv-way{background:var(--paper-3)}
.mv-h{font-size:1.125rem;font-weight:500;letter-spacing:-.02em;margin:0 0 10px}
.mv-tag{display:inline-block;font-size:13px;font-weight:500;padding:2px 8px;margin-left:6px;background:var(--ink);color:var(--paper);vertical-align:2px;letter-spacing:0}
.mv-steps{list-style:decimal;padding-left:1.3em;margin:0 0 14px;display:flex;flex-direction:column;gap:6px;font-size:15px;line-height:1.4;color:var(--ink-2)}
.mv-steps li::marker{color:var(--ink-3);font-variant-numeric:tabular-nums}
#onb details.onb-more{background:transparent!important}
#onb details.onb-more summary{list-style:revert}
.hol-l{display:flex;flex-direction:column;gap:4px;font-size:13px;color:var(--ink-3)}
#drawer-title:focus{outline:none}
#onb-card .rv-past{white-space:normal;height:auto;min-height:44px;padding:10px 14px;text-align:left;justify-content:flex-start;line-height:1.35}
#drawer .mv-head #drawer-title{font-size:1.5rem;line-height:1.1}
</style>''', 1)
