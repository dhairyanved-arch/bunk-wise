# Run by build_v5.py (exec) after home_patch.py. First-run experience:
#  1) a proper welcome: what Bunk Wise is, what it does, privacy, what setup needs (and "I already use Bunk Wise")
#  2) a "Getting started" checklist on Home that ticks itself off (blank version only)
# Works on the globals `t` (page), `CSS`, `PUBLIC`, `CLAUDE`.

# ---- S1. welcome: two clear steps instead of the old three ----
IC_A = '<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M9 16l2 2 4-4"/></svg>'
IC_E = '<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 7V5a2 2 0 0 0-2-2H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/></svg>'
IC_S = '<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="m9 14 2 2 4-4"/></svg>'
NEWS = r'''var LG='3cf7d9e3-318b-4c5d-8713-45365263bfcb',RESTORE=@@RESTORE@@,HAVE=function(){return typeof config!=='undefined'&&config};
function ABOUT(){var h=HAVE();return '<img class="lg" src="'+LG+'" alt=""><h2 id="bwl-t">Bunk smart.</h2><p class="sub">Bunk Wise keeps your attendance, spending and assignments in one place, and tells you exactly how many classes you can still miss.</p><div class="feat"><div class="fc"><div class="ic">@@A@@</div><div><b>Attendance, worked out for you</b><span>Mark each class present or absent. See how many you can skip and still stay above your target.</span></div></div><div class="fc"><div class="ic">@@E@@</div><div><b>Expenses</b><span>Note what you spend and keep to a monthly budget.</span></div></div><div class="fc"><div class="ic">@@S@@</div><div><b>Assignments</b><span>Everything that is due, soonest first, with a reminder on the day.</span></div></div></div><p class="wl-note">No account and no sign-up. Everything stays on your device, and you can back it up any time.</p><div class="act">'+(RESTORE&&!h?'<button class="btn2 gh" data-r type="button">I already use Bunk Wise</button>':'')+'<button class="btn2 pri" data-n type="button">'+(h?'Next':'Get started')+'</button></div>'}
function SETUP(){return '<h2 id="bwl-t">Have these ready.</h2><p class="sub">Setup is a one-time job. You will need:</p><div class="feat"><div class="tip"><em>1</em><span><b>Your semester dates</b> and the attendance you have to keep.</span></div><div class="tip"><em>2</em><span><b>Your subjects</b>, three to twelve of them.</span></div><div class="tip"><em>3</em><span><b>Your weekly timetable</b>, lecture by lecture.</span></div><div class="tip"><em>4</em><span><b>Holidays and exam weeks.</b> Optional, you can add them later.</span></div></div><label for="user-name-input">What should we call you?</label><input type="text" id="user-name-input" autocomplete="given-name" maxlength="40" placeholder="Your first name" value="'+esc(getName())+'"><div class="act"><button class="btn2 gh" data-p type="button">Back</button><button class="btn2 pri" data-d type="button">Start setup</button></div>'}
var S=[ABOUT,function(){return HAVE()?S0[2]():SETUP()}];
'''.replace('@@RESTORE@@', 'true' if PUBLIC else 'false').replace('@@A@@', IC_A).replace('@@E@@', IC_E).replace('@@S@@', IC_S)
t = rep(t, "var S=[function(){", "var S0=[function(){", label='st S0')
t = rep(t, "}];\nfunction render(dir){stp.textContent='Step '+(step+1)+' of 3';", "}];\n" + NEWS + "function render(dir){document.getElementById('bwl').scrollTop=0;stp.textContent='Step '+(step+1)+' of '+S.length;", label='st S new')
t = rep(t, "else if(t.hasAttribute('data-d'))close()});",
        "else if(t.hasAttribute('data-r')){close();setTimeout(function(){try{if(typeof ob!=='undefined'&&ob){ob.mode='restore';renderOnb()}}catch(e){}},450)}else if(t.hasAttribute('data-d'))close()});", label='st click')
t = rep(t, "e.preventDefault();saveName();step++;render();return}", "e.preventDefault();saveName();if(step>=S.length-1)close();else{step++;render()}return}", label='st enter')

CSS = CSS.replace('</style>', r'''
/* ===== welcome page ===== */
#bwl .wl-note{margin:30px 0 0;max-width:46ch;font-size:16px;line-height:1.45;color:var(--on-field-soft)}
#bwl .fc .ic{display:block;color:var(--on-field-soft);line-height:0}
#bwl .tip b{font-weight:600}
html #bwl .fc{align-items:start}
html #bwl .fc .ic{padding-top:2px}
/* the main button stays on screen; tighter on phones */
html #bwl .act{position:sticky;bottom:0;z-index:2;margin-top:28px;padding:18px 0 max(12px,env(safe-area-inset-bottom));background:linear-gradient(to bottom,transparent,var(--welcome-bg) 34%)}
@media (min-width:641px) and (max-height:900px){
  html #bwl .body{justify-content:flex-start;padding-top:16px;padding-bottom:8px}
  html #bwl h2{font-size:clamp(44px,5.4vw,68px)}
  html #bwl img.lg{width:56px;height:56px;margin-bottom:18px}
  html #bwl p.sub{margin-top:14px}
  html #bwl .feat{gap:18px;margin-top:26px}
  html #bwl .fc span{margin-top:4px}
  html #bwl .wl-note{margin-top:20px}
}
@media (max-width:640px){
  html #bwl .body{justify-content:flex-start;padding-top:18px;padding-bottom:8px}
  html #bwl img.lg{width:56px;height:56px;margin-bottom:18px}
  html #bwl .feat{gap:20px;margin-top:26px}
  html #bwl .fc{grid-template-columns:48px 1fr;gap:12px}
  html #bwl .fc .ic svg{width:34px;height:34px}
  html #bwl .fc span{margin-top:4px;font-size:16px}
  html #bwl p.sub{margin-top:16px}
  html #bwl .wl-note{margin-top:22px}
}
''' + '</style>', 1)

# ---- S2. "Getting started" checklist on Home: the blank version only (the personal copies are already set up) ----
if PUBLIC and not globals().get('CLAUDE'):
    t = rep(t, '<div id="hm-cards" class="hm-cards"></div>', '<section id="hm-start" class="gs" hidden aria-label="Getting started"></section>\n    <div id="hm-cards" class="hm-cards"></div>', label='st slot')
    t = rep(t, "$('#hm-day').innerHTML=hmDayHtml();", "$('#hm-day').innerHTML=hmDayHtml();if(typeof renderStart==='function')renderStart();", label='st hook')
    GS = r'''<script>
/* ===== Bunk Wise · Getting started ===== */
function gsItems(){
  const ios=document.documentElement.hasAttribute('data-ios')&&!document.documentElement.hasAttribute('data-standalone');
  const it=[
    {t:'Set up your semester',s:'Dates, subjects and timetable are in.',done:true},
    {t:'Log your first class',s:'Mark a class present or absent. Your numbers start here.',done:!noneLogged(),act:'gs-log',b:'Open the log'},
    {t:'Add an assignment',s:'Put in what is due so it shows on your calendar.',done:AS.items.length>0,act:'gs-as',b:'Add one'},
    {t:'Try expenses',s:'Note a purchase or set a monthly budget.',done:EX.items.length>0||EX.budget>0,act:'gs-ex',b:'Open expenses',opt:true},
    {t:'Save a backup',s:'One file that restores everything on any device.',done:!!asLs('bw_last_backup'),act:'download-backup',b:typeof IOS!=='undefined'&&IOS?'Save backup':'Download backup',opt:true}];
  if(ios)it.push({t:'Add it to your Home Screen',s:'Opens like an app and keeps your data safe.',done:false,act:'gs-hs',b:'Show me how',opt:true});
  return it;
}
function renderStart(){
  const el=$('#hm-start');if(!el)return;
  if(asLs('bw_gs_hide')==='1'){el.hidden=true;return}
  const it=gsItems(),req=it.filter(x=>!x.opt),n=req.filter(x=>x.done).length,all=n===req.length;
  el.hidden=false;
  el.innerHTML=`<div class="gs-h"><div class="min-w-0"><p class="as-eyebrow">Getting started</p><h3 class="gs-t">${all?'The essentials are done.':`${n} of ${req.length} essentials done`}</h3></div><button type="button" class="btn btn-secondary btn-sm" data-act="gs-hide">${all?'Done':'Hide'}</button></div><span class="hm-meter" role="img" aria-label="${n} of ${req.length} essentials done"><i style="--p:${n/req.length};--c:var(--ho-ok)"></i></span><div class="gs-list">${it.map(x=>`<div class="gs-row${x.done?' is-done':''}"><span class="gs-c" aria-hidden="true">${x.done?AS_CHECK:''}</span><div class="gs-x"><b>${x.t}${x.opt?' <em>Optional</em>':''}</b><span>${x.s}</span></div>${x.done||!x.act?'':btn(x.b,{act:x.act,s:'sm'})}</div>`).join('')}</div>`;
}
Object.assign(A,{
  'gs-hide'(){asLs('bw_gs_hide','1');const el=$('#hm-start');if(el)el.hidden=true},
  'gs-log'(){setTab('log');window.scrollTo(0,0)},
  'gs-as'(){asUi.edit=null;asModal()},
  'gs-ex'(){setTab('ex-budget');window.scrollTo(0,0)},
  'gs-hs'(){
    $('#xmodal').innerHTML=`<div class="flex items-center mb-4"><h2 id="xmodal-title">Add to Home Screen</h2>${btn('×',{act:'as-close',icon:1,label:'Close',cls:'ml-auto'})}</div><ol class="mv-steps"><li>Open Bunk Wise in <b>Safari</b>.</li><li>Tap the <b>Share</b> button, the square with an arrow.</li><li>Choose <b>Add to Home Screen</b>, then <b>Add</b>.</li><li>From now on, open Bunk Wise from the new icon.</li></ol><p class="text-sm text-zinc-300">The Home Screen app keeps its own data, separate from Safari. Do this first, then set up inside it (or restore a backup there). Safari can also clear data for sites you have not opened in a week.</p><div class="flex mt-4">${btn('Got it',{v:'primary',act:'as-close',cls:'w-full'})}</div>`;
    Dlg.open($('#xmodal'));
  }
});
if(ui.tab==='home'&&!$('#app').hidden)renderStart();
</script>'''
    t = rep(t, '</body>', GS + '</body>', label='st script')
    CSS = CSS.replace('</style>', r'''
/* ===== getting started ===== */
.gs{display:flex;flex-direction:column;gap:14px;padding:24px;border-radius:var(--r-core,22px);background:var(--paper-2);
  box-shadow:var(--hi,none),0 0 0 var(--ring,6px) var(--shell,transparent),0 0 0 calc(var(--ring,6px) + 1px) var(--hair,transparent),var(--lift,none)}
.gs[hidden]{display:none}
.gs-h{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
.gs-t{margin:0;font:800 1.6rem/1.1 var(--display,inherit);letter-spacing:-.04em}
.gs-list{display:flex;flex-direction:column;gap:10px;margin-top:6px}
.gs-row{display:flex;align-items:center;gap:14px;padding:12px 12px 12px 14px;border-radius:18px;background:var(--tint,var(--paper-3))}
.gs-c{display:grid;place-items:center;flex:none;width:28px;height:28px;border-radius:50%;box-shadow:inset 0 0 0 2px var(--ink-3);color:var(--paper)}
.gs-row.is-done .gs-c{background:var(--ink);box-shadow:none}
html .gs-c svg[stroke-width]{stroke-width:2.4}
.gs-x{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.gs-x b{font-weight:600;font-size:15.5px;line-height:1.25}
.gs-x b em{margin-left:6px;padding:2px 8px;border-radius:999px;font:600 11px/1.4 var(--display,inherit);font-style:normal;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3);background:var(--shell,transparent);vertical-align:1px}
.gs-x span{font-size:13.5px;line-height:1.35;color:var(--ink-3)}
.gs-row.is-done .gs-x{opacity:.62}
@media (max-width:520px){.gs{padding:20px}.gs-row{flex-wrap:wrap;row-gap:10px}.gs-x{flex:1 1 calc(100% - 46px)}.gs-row .btn{margin-left:42px}.gs-t{font-size:1.4rem}}
''' + '</style>', 1)
