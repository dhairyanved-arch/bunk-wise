"""Build the Bunk Wise app (one self-unpacking HTML file) from source/Bunk_Wise_base.html.
Usage: python3 tools/build.py   ->  dist/Bunk_Wise.html
Every replacement must match exactly the expected number of times, or the build stops."""
import base64, json, os, re, sys

CLAUDE = False   # the private in-app edition is not part of this project
PUBLIC = True    # this project builds the blank version everyone starts from
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SRC = ROOT + 'source/Bunk_Wise_base.html'
OUT = ROOT + 'dist/Bunk_Wise.html'
HERE = ROOT

lines = open(SRC, encoding='utf-8').read().split('\n')
MAN_I = next(i for i, l in enumerate(lines) if '<script type="__bundler/manifest">' in l)
TPL_I = next(i for i, l in enumerate(lines) if '<script type="__bundler/template">' in l)
man = json.loads(re.search(r'<script type="__bundler/manifest">(.*)</script>', lines[MAN_I]).group(1))
tpl = json.loads(re.search(r'<script type="__bundler/template">(.*)</script>', lines[TPL_I]).group(1))

def rep(s, old, new, count=1, label=''):
    n = s.count(old)
    if n != count:
        sys.exit(f'FAIL [{label or old[:60]}]: expected {count}, found {n}')
    return s.replace(old, new)

LOGO = '3cf7d9e3-318b-4c5d-8713-45365263bfcb'
MARK_SVG = open(HERE + 'assets/mark.svg', encoding='utf-8').read().strip()
TOUCH_PNG = base64.b64encode(open(HERE + 'assets/logo_touch_180.png', 'rb').read()).decode()
FAV_PNG = base64.b64encode(open(HERE + 'assets/logo_64.png', 'rb').read()).decode()

# ---------- 1. flat vector logo replaces the glossy neon PNG ----------
LOGO_WEBP = open(HERE + 'assets/logo_512.webp', 'rb').read()   # your logo (from your original file)
man[LOGO] = {'mime': 'image/webp', 'compressed': False, 'data': base64.b64encode(LOGO_WEBP).decode()}

t = tpl

# ---------- 2. iPhone head tags ----------
t = rep(t, '<meta name="viewport" content="width=device-width, initial-scale=1">',
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
    '<meta name="theme-color" content="#f7f9f8">'
    '<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">'
    '<meta name="apple-mobile-web-app-title" content="Bunk Wise">'
    '<meta name="apple-mobile-web-app-status-bar-style" content="default">'
    '<meta name="format-detection" content="telephone=no">'
    f'<link rel="apple-touch-icon" href="data:image/png;base64,{TOUCH_PNG}"><link rel="icon" type="image/png" href="data:image/png;base64,{FAV_PNG}">'
    # iOS flags, ask Safari to keep our storage, keep theme-color in step with the app theme
    '<script>try{var de=document.documentElement,ua=navigator.userAgent;'
    'if(/iP(hone|od|ad)/.test(ua)||(navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1))de.setAttribute("data-ios","");'
    'if(navigator.standalone||matchMedia("(display-mode: standalone)").matches)de.setAttribute("data-standalone","");'
    'if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(function(){});'
    'var tc=function(){var m=document.querySelector(\'meta[name="theme-color"]\');if(m)m.content=de.dataset.theme==="dark"?"#08151a":"#f7f9f8"};'
    'tc();new MutationObserver(tc).observe(de,{attributes:true,attributeFilter:["data-theme"]})}catch(e){}</script>',
    label='viewport')

# ---------- 3. phone detection: a phone in landscape is still a phone ----------
t = rep(t, '(matchMedia("(pointer:coarse)").matches&&w<=900)',
        '(matchMedia("(pointer:coarse)").matches&&Math.min(w,innerHeight)<=600)', label='vm head')
t = rep(t, "(matchMedia('(pointer:coarse)').matches&&w<=900)",
        "(matchMedia('(pointer:coarse)').matches&&Math.min(w,innerHeight)<=600)", label='isMob')

# ---------- 4. header: plain "Aa" text-size button, named properly ----------
t = rep(t, '<button id="customize-btn" data-act="toggle-customizer" aria-expanded="false" aria-controls="customizer" class="btn btn-secondary btn-sm">',
        '<button id="customize-btn" data-act="toggle-customizer" aria-expanded="false" aria-controls="customizer" aria-label="Text size and layout" class="btn btn-secondary btn-sm">',
        label='customize-btn')

# ---------- 5. analytics sub-tabs: short, sentence-case labels ----------
t = rep(t, 'data-v="safe">Safe Bunks &amp; Sim</button>', 'data-v="safe">Safe bunks</button>', label='msub safe')
t = rep(t, 'data-v="trends">Trends &amp; Insights</button>', 'data-v="trends">Trends</button>', label='msub trends')

# ---------- 6. greeting: no bare "Hello." when there is no name ----------
t = rep(t, "$('#greet').textContent=n?`Hello, ${n}.`:'Hello.';", "$('#greet').textContent=n?`Hello, ${n}.`:'';", label='greet showApp')
t = rep(t, "$('#greet').textContent=config.profile.name?`Hello, ${config.profile.name}.`:'Hello.'",
        "$('#greet').textContent=config.profile.name?`Hello, ${config.profile.name}.`:''", label='greet settings')
t = rep(t, "g.textContent=n?'Hello, '+n+'.':'Hello.'", "g.textContent=n?'Hello, '+n+'.':''", label='greet welcome')

# ---------- 7. setTab exposes the tab so CSS can drop the hero on Analytics (phone) ----------
t = rep(t, 'function setTab(t){\n  ui.tab=t;', 'function setTab(t){\n  ui.tab=t;document.documentElement.dataset.tab=t;', label='setTab')

# ---------- 8. touch-neutral wording ----------
t = rep(t, 'Drop a backup .json here, or click to browse', 'Choose a backup file (.json), or drop it here', label='restore copy')
t = rep(t, ' here, or click to browse</div>', ' here, or choose files</div>', label='onb copy')
t = rep(t, '>Click on a bar to simulate bunking 1 class.</p>', '>Tap a bar to simulate missing 1 class.</p>', label='safe hint')

# ---------- 9. Home Screen note in Settings (iPhone Safari only) ----------
t = rep(t, "${btn('Download backup (.json)',{v:'primary',act:'download-backup'})}",
        "<p class=\"ios-note text-xs text-zinc-400\">On iPhone, add Bunk Wise to your Home Screen: tap Share, then Add to Home Screen. "
        "Safari can wipe a website's saved data if you don't open it for 7 days. The Home Screen app keeps it. Save a backup now and then as well.</p>"
        "${btn(IOS?'Save backup (.json)':'Download backup (.json)',{v:'primary',act:'download-backup'})}", label='ios note')

# ---------- 10. saving files: iPhone gets the Share sheet (Save to Files), others a normal download ----------
t = rep(t, "function download(name,text){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:'application/json'}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}",
        "const IOS=document.documentElement.hasAttribute('data-ios');\n"
        "async function saveFile(name,blob){\n"
        "  if(IOS&&navigator.canShare&&navigator.share){try{const f=new File([blob],name,{type:blob.type});if(navigator.canShare({files:[f]})){await navigator.share({files:[f]});return true}}catch(e){if(e&&e.name==='AbortError')return false}}\n"
        "  const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1500);return true}\n"
        "function download(name,text){return saveFile(name,new Blob([text],{type:'application/json'}))}",
        label='download helper')
t = rep(t, "  'download-backup'(){\n", "  async 'download-backup'(){\n", label='backup async')
t = rep(t, "    const url=URL.createObjectURL(new Blob([JSON.stringify(payload,null,2)],{type:'application/json'})),a=document.createElement('a');\n"
           "    a.href=url;a.download=`Attendance_Backup_${TODAY}.json`;document.body.appendChild(a);a.click();document.body.removeChild(a);setTimeout(()=>URL.revokeObjectURL(url),1000);toast('Backup downloaded')},",
        "    if(await saveFile(`Attendance_Backup_${TODAY}.json`,new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}))){try{localStorage.setItem('bw_last_backup',new Date().toISOString())}catch(e){}toast(IOS?'Backup saved':'Backup downloaded')}},",
        label='backup save')
t = rep(t, "/^(backup downloaded|backup restored|", "/^(backup downloaded|backup saved|backup restored|", label='toast tone')
t = rep(t, "    const url=URL.createObjectURL(new Blob(['\ufeff'+rows.map(r=>r.map(q).join(',')).join('\\n')],{type:'text/csv'})),a=document.createElement('a');\n"
           "    a.href=url;a.download=`Expenses_${exUi.month}.csv`;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);\n",
        "    saveFile(`Expenses_${exUi.month}.csv`,new Blob(['\ufeff'+rows.map(r=>r.map(q).join(',')).join('\\n')],{type:'text/csv'}));\n",
        label='csv save')

# ---------- 10a. wizard bug: "Copy Monday to all" also filled the hidden Saturday, turning a 5-day week into 6 ----------
t = rep(t, "const sch={};DAYS.forEach((d,i)=>sch[d]=wz.sched[i+1].map(id=>id));",
        "const sch={};DAYS.forEach((d,i)=>sch[d]=i<wz.days?wz.sched[i+1].map(id=>id):[]);", label='wz days bug')
t = rep(t, "hd('Review before launch','Check what was detected. You can still change subjects and holidays here.')",
        "hd('Check everything','Look it over before you start. You can still switch subjects off and add holidays here.')", label='review head')
t = rep(t, 'class="${BTN} ml-auto">Launch dashboard</button>', 'class="${BTN} ml-auto">Start tracking</button>', label='launch label')

# ---------- 10b. empty subject cards say it once ----------
t = rep(t, "msg=r.pct==null?'No classes logged yet':", "msg=r.pct==null?'Not logged yet':", label='card msg')
t = rep(t, '<span class="num text-zinc-400 shrink-0">${r.o.p}/${r.h}</span>',
        '${r.h?`<span class="num text-zinc-400 shrink-0">${r.o.p}/${r.h}</span>`:\'\'}', label='card count')

# ---------- 10c. one name, plain words: welcome screens rewritten without the stock AI phrasing ----------
t = rep(t, '<b>BunkWise</b><em>Bunk Smart</em>', '<b>Bunk Wise</b><em>Bunk smart</em>', label='splash name')
t = rep(t, '<h2 id="bwl-t">Welcome to BunkWise.</h2><p class="sub">Your intelligent, zero-backend academic attendance companion.</p>',
        '<h2 id="bwl-t">Welcome to Bunk Wise.</h2><p class="sub">Mark each class present or absent. Bunk Wise works out how many you can still miss and stay above your target.</p>',
        label='welcome 1')
t = rep(t, 'placeholder="Enter your name (e.g., Alex)"', 'placeholder="Your first name"', label='welcome name')
t = rep(t, '<h2 id="bwl-t">What BunkWise can do</h2><p class="sub">Three things that make tracking attendance effortless.</p>',
        '<h2 id="bwl-t">What it does</h2><p class="sub">Everything stays on this device. Nothing is sent anywhere.</p>', label='welcome 2')
t = rep(t, '<b>Strict 75% Logic &amp; Safe Bunks</b><span>Automatically calculates exactly how many classes you can safely miss or need to attend.</span>',
        '<b>Safe bunks for every subject</b><span>How many classes you can miss and stay on target, or how many you need to attend to get back.</span>', label='feat 1')
t = rep(t, '<b>Interactive What-If Simulator</b><span>Switch on simulation to mark absences and preview attendance changes instantly, without saving.</span>',
        '<b>What-if mode</b><span>Try missing a few classes and see the result first. Nothing is saved while it is on.</span>', label='feat 2')
t = rep(t, '<div class="ic">2x</div><div><b>Dual Desktop &amp; Mobile Modes</b><span>Adapts from a multi-column grid on laptops to a native-feeling mobile view.</span>',
        '<div class="ic">&#8377;</div><div><b>Expenses</b><span>Note what you spend each month and see it against a budget.</span>', label='feat 3')
t = rep(t, '<span>Tap any day in the monthly calendar to review or update past attendance logs.</span>',
        '<span>Tap any day in the calendar to fill in or change what you logged.</span>', label='tip 1')
t = rep(t, '<span>Open the settings icon in the header to change your name, view mode, target and font size.</span>',
        '<span>Settings holds your name, subjects, target and backups. On a phone it is in the bar at the bottom.</span>', label='tip 2')
t = rep(t, '<span>Use Customize to drag and resize the dashboard cards, or pick a font size from 13px to 18px in settings.</span>',
        '<span>Tap Aa at the top to make the text bigger or smaller.</span>', label='tip 3')
t = rep(t, 'data-d type="button">Get Started &rarr;</button>', 'data-d type="button">Start</button>', label='start btn')

# ---------- 11. splash: once per session, shorter, and the same flat splash in both themes ----------
t = rep(t, "},500)},1800)}};", "},450)},1100)}};", label='splash time')
t = rep(t, "if(seen)window.bwSplash.play()})();",
        "var again=false;try{again=sessionStorage.getItem('bw_splash')==='1';sessionStorage.setItem('bw_splash','1')}catch(e){}if(seen&&!again)window.bwSplash.play()})();",
        label='splash once')
dark_start = t.index('html[data-theme=dark] #splash{position:fixed')
dark_end = t.index('/* ===== dark theme: same teal')
t = t[:dark_start] + t[dark_end:]
t = t.replace('html:not([data-theme=dark]) #splash', '#splash')

# ---------- 12. CSS: iPhone/Safari + critique fixes, loaded last ----------
CSS = r'''<style id="v5">
/* ===== v5 · iPhone and Safari ===== */
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
button,a,label,summary,[data-act],input,select,textarea{-webkit-tap-highlight-color:transparent;touch-action:manipulation}
#app.min-h-screen{min-height:100vh;min-height:100dvh}
#drawer{max-height:88vh;max-height:calc(100dvh - 2rem - env(safe-area-inset-top) - env(safe-area-inset-bottom))}
#drawer,#xmodal,#onb,#bwl{overscroll-behavior:contain}
html:has(.dlg.open),html:has(.dlg.open) body{overflow:hidden}
/* notch and home-bar room (needs viewport-fit=cover) */
.max-w-6xl{padding-left:max(clamp(16px,2.8vw,40px),env(safe-area-inset-left))!important;padding-right:max(clamp(16px,2.8vw,40px),env(safe-area-inset-right))!important}
html[data-frame] .max-w-6xl{padding-left:16px!important;padding-right:16px!important}
#greet-wrap .hero-in{padding-left:max(clamp(16px,2.8cqw,40px),env(safe-area-inset-left));padding-right:max(clamp(16px,2.8cqw,40px),env(safe-area-inset-right))}
html[data-view-mode=mobile] #greet-wrap .hero-in{padding-left:max(16px,env(safe-area-inset-left));padding-right:max(16px,env(safe-area-inset-right))}
html[data-view-mode=mobile] #bnav{padding-left:env(safe-area-inset-left);padding-right:env(safe-area-inset-right)}
#toast{bottom:calc(1.5rem + env(safe-area-inset-bottom))}
html[data-view-mode=mobile] #toast{bottom:calc(56px + 12px + env(safe-area-inset-bottom))}
#bwl .card{padding-left:max(clamp(20px,3.2vw,40px),env(safe-area-inset-left));padding-right:max(clamp(20px,3.2vw,40px),env(safe-area-inset-right));padding-bottom:max(clamp(20px,3.2vw,40px),env(safe-area-inset-bottom))}
/* form controls: no iOS inner shadow or rounding, and no zoom-in when a field is tapped */
input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=file]),select,textarea{-webkit-appearance:none;appearance:none;border-radius:0}
input[type=checkbox].sw{-webkit-appearance:none}
@supports (-webkit-touch-callout:none){input,select,textarea{font-size:max(16px,1em)!important}}
input[type=date]{min-width:0;max-width:100%;min-height:44px;display:block}
input[type=date]::-webkit-date-and-time-value{text-align:left;margin:0}
/* touch screens have no hover: stop cards and buttons sticking in their hover look after a tap */
@media (hover:none){
  .grid-stack:not(.editing)>.grid-stack-item>.grid-stack-item-content:not(.ho-flush):not(.ho-hero):hover,
  #onb-card button[data-act=ob][class*=text-left]:hover,.brand:hover img{transform:none}
  .btn-secondary:not([aria-pressed=true]):not(.is-sel):hover{background:var(--paper-3);color:var(--ink)}
  .btn-primary:not(.is-sel):hover{background:var(--ink)}
  .border-transparent.btn:hover{background:transparent}
  #log-kpis .hv,#kpis .hv{display:none}
  .ex-del{opacity:1}
}
.ios-note{display:none;margin-bottom:10px}
html[data-ios]:not([data-standalone]) .ios-note{display:block}

/* ===== v5 · design critique fixes ===== */
/* header on phones: three clear controls, not four cryptic ones (view mode already lives in Settings) */
html[data-view-mode=mobile] #vm-btn{display:none}
html[data-view-mode=mobile] #customize-btn svg{display:none}
html[data-view-mode=mobile] #customize-btn{font-size:17px;letter-spacing:-.02em}
/* hero: no lonely "Hello."; on phones show the semester line instead of nothing */
#greet:empty{display:none}
html[data-view-mode=mobile] #greet-wrap #sub{display:block;margin-top:2px;font-size:15px;line-height:1.35}
html[data-view-mode=mobile] #greet:empty+#sub{margin-top:0}
/* on a phone, Analytics opens on the numbers, not on a second copy of the hero */
html[data-view-mode=mobile][data-tab=analytics] #greet-wrap{display:none}
/* day list: show the whole subject name, never "Ideation & Inno…" */
#lecture-list-container .truncate{white-space:normal;overflow:visible;text-overflow:clip;overflow-wrap:anywhere;line-height:1.25}
/* analytics cards on phones sit on one even rhythm */
html[data-view-mode=mobile] #agrid{gap:10px!important}
/* arrows big enough to read */
[data-act=shift-week],[data-act=shift-month],[data-act=cal-shift],[data-act=ex-prev],[data-act=ex-next]{font-size:24px;line-height:1;padding-bottom:3px}
/* desktop layout on narrow screens (iPad split view, small laptops): header buttons go icon-only instead of spilling sideways */
@media (max-width:1079px){header .ml-auto .btn>span.sm\:inline{display:none!important}}
/* warning banner on small phones: its buttons wrap instead of running off the edge */
html[data-view-mode=mobile] #warning-banner-container .alert>.shrink-0{flex:1 1 100%;min-width:0}
html[data-view-mode=mobile] #warning-banner-container .alert>.shrink-0 .btn{flex:1 1 auto;white-space:normal;height:auto;min-height:44px;padding-top:8px;padding-bottom:8px;text-align:center}
/* welcome in dark mode: the main button was the same colour as the page, so it read as plain text */
html[data-theme=dark] #bwl .pri{background:#e9f3f2;color:#08151a}
html[data-theme=dark] #bwl .pri:hover{background:#cfe3e2}
#bwl .tip em{font-style:normal}
/* setup wizard on phones: nothing runs off the edge, and every remove button is big enough to tap */
#onb-card .flex.gap-2:has(>#w-sub){flex-wrap:wrap}
#onb-card #w-sub{flex:1 1 100%}
#onb-card #w-code{flex:1 1 0;width:auto}
#onb-card .flex.gap-2.mb-4:has([data-act=wz-copy]){flex-wrap:wrap}
#onb-card .flex.gap-2:has(>.hol-l){display:grid;grid-template-columns:1fr 1fr;gap:10px}
#onb-card .flex.gap-2:has(>.hol-l)>input,#onb-card .flex.gap-2:has(>.hol-l)>button{grid-column:1/-1;width:100%}
#onb-card .hol-l .field-date{width:100%}
#onb-card [data-act=wz-rmper],#onb-card [data-act=wz-rmsub],#onb-card [data-act=wz-rmhol],#onb-card [data-act=rv-rmhol],#onb-card [data-act=rm-file]{min-width:36px;min-height:36px;display:inline-flex;align-items:center;justify-content:center;font-size:20px;line-height:1}
@media (max-width:640px){
  #onb-card [data-act=wz-copy]{flex:1 1 100%;margin-left:0}
  #onb-card .rounded-xl.p-2\.5>span.w-24{flex:1 1 100%;width:auto}
  #onb-card select[data-ch=wz-addper]{flex:1 1 100%;width:100%;margin-left:0}
}
/* the attendance warning belongs to Attendance, not Expenses */
html[data-sec=expenses] #warning-banner-container{display:none}
/* one flat brand square everywhere (the glossy neon PNG is gone) */
header .brand img,#onb-card>div:first-child.flex img,#bwl img.lg,#splash .lg img{border-radius:22%}
</style>'''
exec(open(HERE + 'tools/public_patch.py', encoding='utf-8').read())   # blank version: setup wizard first, guided backup / move-device flow
exec(open(HERE + 'tools/as_patch.py', encoding='utf-8').read())   # assignments section, all builds
exec(open(HERE + 'tools/home_patch.py', encoding='utf-8').read())   # home page, sample data, all builds
exec(open(HERE + 'tools/start_patch.py', encoding='utf-8').read())   # first-run welcome + getting-started checklist
exec(open(HERE + 'tools/hv_patch.py', encoding='utf-8').read())   # visual layer, all builds
exec(open(HERE + 'tools/pt_patch.py', encoding='utf-8').read())   # Pointer section (SGPA calculator)
t = rep(t, '</style>\n</head>', '</style>\n' + CSS + '\n</head>', label='css inject')

# ---------- 13. outer loader: phone viewport, clear messages instead of a stuck screen ----------
outer = '\n'.join(lines)
outer = rep(outer, '<meta charset="utf-8">\n  <title>Bunk Wise</title>',
            '<meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n  <title>Bunk Wise</title>',
            label='outer viewport')
msg_css = ('#__bundler_msg{position:fixed;inset:0;z-index:10001;display:flex;flex-direction:column;justify-content:center;gap:14px;'
           'padding:28px;background:#06525c;color:#f7f9f8;font:17px/1.45 -apple-system,BlinkMacSystemFont,sans-serif}'
           '#__bundler_msg b{font-size:28px;line-height:1.1;font-weight:600;letter-spacing:-.02em}')
outer = rep(outer, '    #__bundler_placeholder { color: #999; font-size: 14px; }\n',
            '    #__bundler_placeholder { color: #999; font-size: 14px; }\n    ' + msg_css + '\n', label='outer css')
outer = rep(outer,
    '<div style="position:fixed;bottom:12px;left:12px;font:13px/1.4 -apple-system,BlinkMacSystemFont,sans-serif;color:#999;background:rgba(255,255,255,0.9);padding:6px 12px;border-radius:6px;box-shadow:0 1px 4px rgba(0,0,0,0.08);z-index:10000;">\n      This page requires JavaScript to display.\n    </div>',
    '<div id="__bundler_msg"><b>This preview can\'t run Bunk Wise.</b><span>The Files app and Mail only show a still preview. Open Bunk Wise from its web link in Safari instead, then tap Share, Add to Home Screen.</span></div>',
    label='noscript')
thumb_old = re.search(r'<div id="__bundler_thumbnail">.*?</div>', outer).group(0)
outer = rep(outer, thumb_old, '<div id="__bundler_thumbnail" style="background:#06525c"><div style="width:96px;height:96px">'
            + '<img alt="" width="96" height="96" style="border-radius:22%;display:block" src="data:image/webp;base64,' + base64.b64encode(LOGO_WEBP).decode() + '">' + '</div></div>', label='thumb')
outer = rep(outer, "  try {\n    const manifestEl = document.querySelector('script[type=\"__bundler/manifest\"]');",
    "  // Bunk Wise needs Safari 16.4 / iOS 16.4 or newer. Say so plainly instead of hanging on \"Unpacking\".\n"
    "  var okBrowser = typeof DecompressionStream !== 'undefined' && window.CSS && CSS.supports && CSS.supports('color', 'color-mix(in oklab, red, blue)');\n"
    "  if (!okBrowser) {\n"
    "    if (loading) loading.remove();\n"
    "    var m = document.createElement('div'); m.id = '__bundler_msg';\n"
    "    m.innerHTML = '<b>Please update your browser.</b><span>Bunk Wise needs iOS 16.4 or newer on iPhone and iPad (Settings, General, Software Update), or a current Chrome, Edge, Firefox or Safari on a computer.</span>';\n"
    "    document.body.appendChild(m); return;\n"
    "  }\n\n"
    "  try {\n    const manifestEl = document.querySelector('script[type=\"__bundler/manifest\"]');",
    label='browser check')


# ---------- write ----------
out_lines = outer.split('\n')
mi = next(i for i, l in enumerate(out_lines) if '<script type="__bundler/manifest">' in l)
ti = next(i for i, l in enumerate(out_lines) if '<script type="__bundler/template">' in l)
out_lines[mi] = '  <script type="__bundler/manifest">' + json.dumps(man, separators=(',', ':')) + '</script>'
tj = json.dumps(t, ensure_ascii=False).replace('</', '<\\/')
out_lines[ti] = '  <script type="__bundler/template">' + tj + '</script>'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('\n'.join(out_lines))
print('OK', OUT, len('\n'.join(out_lines)), 'bytes')
