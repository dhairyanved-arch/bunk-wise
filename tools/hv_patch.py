# Run by build_v5.py (exec) for every build, last of all patches. Works on the globals `t` (page) and `CSS`.
# The look: "Soft Structuralism" - silver surfaces, nested double-bezel cards, pill controls, a floating nav island,
# slow spring-like motion, Plus Jakarta Sans for display type. Same brand teal, same features and data.

# ---- H1. real corner radii for every utility (the old flat theme set them all to 0) ----
t = rep(t, '--radius-xs:0px;--radius-sm:0px;--radius-md:0px;--radius-lg:0px;--radius-xl:0px;--radius-2xl:0px;--radius-3xl:0px;',
        '--radius-xs:6px;--radius-sm:8px;--radius-md:12px;--radius-lg:16px;--radius-xl:22px;--radius-2xl:28px;--radius-3xl:36px;', label='hv radii')
# ---- H2. the old "nothing glows, blurs or shadows" ban is lifted (soft ambient shadows and glass are part of this look) ----
t = rep(t, '*,*::before,*::after{box-shadow:none!important;text-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}',
        '*,*::before,*::after{text-shadow:none!important}', label='hv unban')

# ---- H3. hero: eyebrow tag above the headline, button with its own arrow circle ----
t = rep(t, '<div id="greet-wrap"><div class="hero-in"><h1 id="hero-h" aria-live="polite">',
        '<div id="greet-wrap"><div class="hero-in"><span class="eyebrow" id="eyebrow"></span><h1 id="hero-h" aria-live="polite">', label='hv eyebrow')
ARROW = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
t = rep(t, '<button type="button" class="btn-hero" id="hero-cta" data-act="log-today">Log today\'s classes</button>',
        '<button type="button" class="btn-hero" id="hero-cta" data-act="log-today"><span class="lbl">Log today\'s classes</span><span class="ico" aria-hidden="true">' + ARROW + '</span></button>', label='hv cta')
t = rep(t, "set('#hero-cta',hasClasses(TODAY)", "set('#hero-cta .lbl',hasClasses(TODAY)", label='hv cta text')
t = rep(t, "$('#sub').textContent=", "$('#eyebrow').textContent=`${fmt(s,{day:'numeric',month:'short'})} to ${fmt(e,{day:'numeric',month:'short'})} · ${T()}% target`;$('#sub').textContent=", label='hv eyebrow text')

# ---- H4. content settles in as it scrolls into view (IntersectionObserver, opacity + transform only) ----
REVEAL = r'''<script>(function(){try{
if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var sel='#view-home>*,#view-log>*,#view-analytics>*,#view-expenses>*,#view-assignments>*,#agrid>.grid-stack-item,#exp-overview>*,#exp-overview .grid>section';
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('rv-in');io.unobserve(e.target)}})},{threshold:.06,rootMargin:'0px 0px -5% 0px'});
document.documentElement.classList.add('js-rv');var i=0;
document.querySelectorAll(sel).forEach(function(el){el.style.setProperty('--rv-i',String(i++%4));el.classList.add('rv');io.observe(el)});
}catch(e){document.documentElement.classList.remove('js-rv')}})();</script>'''
t = rep(t, '</body>', REVEAL + '</body>', label='hv reveal')

HV_CSS = r'''
/* ===== high-end layer: soft structuralism ===== */
html:root{
  --paper:#e9eded;--paper-2:#fbfcfc;--paper-3:#e0e7e7;--paper-4:#c9d6d6;
  --shell:rgba(6,82,92,.05);--hair:rgba(6,82,92,.11);--glass:rgba(249,251,251,.9);--tint:color-mix(in oklab,var(--ink) 6%,var(--paper-2));
  --hi:inset 0 1px 1px rgba(255,255,255,.95);
  --lift:0 1px 2px rgba(6,50,58,.04),0 14px 30px -14px rgba(6,60,70,.16),0 40px 70px -32px rgba(6,60,70,.14);
  --ease:cubic-bezier(.32,.72,0,1);--gut:clamp(16px,2.8vw,40px);--ring:6px;--r-core:22px;
  --display:"Plus Jakarta Sans","Hanken Grotesk",system-ui,-apple-system,sans-serif;
  --header-h:calc(4rem + 78px);
}
html[data-theme=dark]{
  --paper:#050f13;--paper-2:#0d1f25;--paper-3:#15303a;--paper-4:#27505b;
  --shell:rgba(255,255,255,.035);--hair:rgba(255,255,255,.09);--glass:rgba(9,22,28,.9);
  --hi:inset 0 1px 1px rgba(255,255,255,.07);
  --lift:0 1px 2px rgba(0,0,0,.3),0 18px 40px -16px rgba(0,0,0,.65),0 44px 80px -36px rgba(0,0,0,.6);
}
html[data-view-mode=mobile]{--header-h:calc(4rem + 84px)}
/* ---- professional colour set: muted, evenly spaced, readable on white; status colours kept distinct from subject colours ---- */
html:root{
  --sub-1:#007b88;--sub-2:#a04d39;--sub-3:#635ea8;--sub-4:#2d7b44;--sub-5:#9f495a;--sub-6:#2d6ca8;--sub-7:#876200;--sub-8:#8d4e88;--sub-9:#007e6b;--sub-10:#985611;--sub-11:#7d549a;--sub-12:#5a741e;
  --ho-ok:#2f9467;--ho-warn:#c78500;--ho-bad:#d1473d;--ho-info:#3b82c4;--ho-sim:#8b63ad;--tx-ok:#1f7a4f;--tx-warn:#8f5a00;--tx-bad:#b3382c;
  --color-emerald-300:#5f9f7a;--color-emerald-400:#1f7a4f;--color-emerald-500:#1f7a4f;--color-red-300:#c4685d;--color-red-400:#b3382c;--color-red-500:#b3382c;
  --color-amber-400:#8f5a00;--color-amber-500:#8f5a00;--color-blue-400:#2d6ca8;--color-blue-500:#2d6ca8;--color-violet-400:#7d549a;--color-violet-500:#7d549a;
}
html[data-theme=dark]{
  --sub-1:#4fc4d1;--sub-2:#ec9983;--sub-3:#aaa8f1;--sub-4:#7fc48e;--sub-5:#eb95a2;--sub-6:#7cb6f1;--sub-7:#d0ac5f;--sub-8:#d799d1;--sub-9:#59c7b4;--sub-10:#e2a16b;--sub-11:#c69ee3;--sub-12:#a2bd71;
  --ho-ok:#7fc48e;--ho-warn:#e2b25f;--ho-bad:#f0948a;--ho-info:#7cb6f1;--ho-sim:#c69ee3;--tx-ok:#7fc48e;--tx-warn:#e2b25f;--tx-bad:#f0948a;
  --color-emerald-300:#9be0a6;--color-emerald-400:#7fc48e;--color-emerald-500:#7fc48e;--color-red-300:#ffb4a8;--color-red-400:#f0948a;--color-red-500:#f0948a;
  --color-amber-400:#e2b25f;--color-amber-500:#e2b25f;--color-blue-400:#7cb6f1;--color-blue-500:#7cb6f1;--color-violet-400:#c69ee3;--color-violet-500:#c69ee3;
}

svg[stroke-width]{stroke-width:1.5}

/* type: display face for headings and big numbers */
html h1,html h2,html h3,html .wordmark,html .kpi-fig,html .mv-h,html #drawer h2,html #xmodal h2{font-family:var(--display)}
html .kpi-fig{font-weight:800;letter-spacing:-.045em;font-size:clamp(2.3rem,4.6vw,3.7rem)}
html #agrid h3{font-weight:700;letter-spacing:-.03em}
html #drawer h2,html #xmodal h2{font-weight:800;letter-spacing:-.04em;font-size:1.7rem;line-height:1.08}

/* page rhythm: more air between blocks */
html main[id^=view-]{gap:30px}
html main[id^=view-].py-8{padding-top:30px;padding-bottom:40px}
html #log-kpis,html #ex-kpis{gap:18px!important}
html #kpis{gap:18px!important}
html[data-view-mode=mobile] #view-log,html[data-view-mode=mobile] #view-analytics,html[data-view-mode=mobile] #view-expenses,html[data-view-mode=mobile] #view-assignments,html[data-view-mode=mobile] #view-home{gap:20px;padding-top:22px}
html[data-view-mode=mobile] #log-kpis,html[data-view-mode=mobile] #ex-kpis{gap:16px!important}
html[data-view-mode=mobile] #agrid{gap:22px 16px!important}
html[data-view-mode=mobile] #app{padding-bottom:calc(104px + env(safe-area-inset-bottom))}

/* ---- the double bezel: a core inside a machined shell (rings made from spread shadows, so the curves stay concentric) ---- */
html .kpi:not(.kpi-flat),html section.bg-zinc-900,html #strip-sec,html #month-sec,html #day,
html .grid-stack>.grid-stack-item>.grid-stack-item-content:not(.ho-flush):not(.ho-hero){
  background:var(--paper-2);border-radius:var(--r-core);
  box-shadow:var(--hi),0 0 0 var(--ring) var(--shell),0 0 0 calc(var(--ring) + 1px) var(--hair),var(--lift);
}
html .kpi:not(.kpi-flat){padding:24px}
html section.bg-zinc-900,html #strip-sec,html #month-sec,html #day{padding:24px}
html .grid-stack>.grid-stack-item>.grid-stack-item-content{padding:26px}
html[data-view-mode=mobile] .grid-stack>.grid-stack-item>.grid-stack-item-content:not(.ho-flush):not(.ho-hero){padding:18px}
html .grid-stack>.grid-stack-item>.grid-stack-item-content:not(.ho-flush)[data-tone=bad]{background:color-mix(in oklab,var(--ho-bad) 9%,var(--paper-2))}
html #log-kpis .hv,html #kpis .hv{border-radius:var(--r-core);background:var(--tint)}
html #m-month-acc{border-radius:20px!important;background:var(--paper-2)!important;box-shadow:var(--hi),0 0 0 var(--ring) var(--shell),0 0 0 calc(var(--ring) + 1px) var(--hair)!important}

/* ---- hero: a floating teal slab with its own bezel ---- */
html #greet-wrap{margin:16px auto 0!important;width:calc(100% - 2*var(--gut))!important;max-width:1680px!important;border-radius:36px;
  box-shadow:0 0 0 var(--ring) var(--shell),0 0 0 calc(var(--ring) + 1px) var(--hair),var(--lift)}
html #greet-wrap .hero-in{padding-top:clamp(30px,4.2cqw,64px);padding-bottom:clamp(26px,3cqw,44px);padding-left:clamp(22px,3.4cqw,52px);padding-right:clamp(22px,3.4cqw,52px)}
html[data-view-mode=mobile] #greet-wrap .hero-in{padding:26px 22px 22px}
html #hero-h{font-family:var(--display);font-weight:800;letter-spacing:-.05em;line-height:.96}
html #hero-h .ln{padding-bottom:.12em;margin-bottom:-.12em}
html[data-view-mode=mobile] #hero-h{font-size:clamp(32px,10cqw,60px)}
html .eyebrow{display:inline-flex;align-items:center;margin-bottom:22px;padding:7px 14px;border-radius:999px;font:600 10.5px/1 var(--display);letter-spacing:.2em;text-transform:uppercase;
  color:var(--on-field-soft);background:rgba(255,255,255,.1);box-shadow:inset 0 0 0 1px rgba(255,255,255,.2)}
html .eyebrow:empty{display:none}
html #greet-wrap #sub,html[data-view-mode=mobile] #greet-wrap #sub{display:none}
html .btn-hero{display:inline-flex;align-items:center;gap:22px;height:64px;padding:0 8px 0 30px;border-radius:999px;font:600 16px/1 var(--display);letter-spacing:-.01em;
  background:#f7f9f8;color:#06525c;box-shadow:0 18px 30px -16px rgba(0,0,0,.45);transition:transform .6s var(--ease),background .4s var(--ease)}
html .btn-hero .ico{display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:#06525c;color:#f7f9f8;transition:transform .6s var(--ease)}
html .btn-hero:hover .ico{transform:translate(3px,-2px) scale(1.07)}
html .btn-hero:active{transform:scale(.98)}
html[data-view-mode=mobile] .btn-hero{width:100%;justify-content:space-between}

/* ---- floating glass nav island (sticky, so blur is allowed here) ---- */
html header.sticky{background:transparent!important;pointer-events:none}
html header.sticky>*{pointer-events:auto}
html header.sticky>div.max-w-6xl{margin:12px auto 0!important;width:calc(100% - 2*var(--gut));max-width:1120px!important;height:64px;padding:0 10px 0 16px!important;border-radius:999px;
  background:var(--glass);-webkit-backdrop-filter:blur(22px) saturate(1.5);backdrop-filter:blur(22px) saturate(1.5);box-shadow:var(--hi),0 0 0 1px var(--hair),var(--lift)}
html header .brand img{width:40px!important;height:40px!important;border-radius:22%;object-fit:cover}
html header .brand{border-radius:14px;transition:transform .5s var(--ease)}
html header .brand:hover img{transform:rotate(-6deg) scale(1.06)}
html header .brand:active{transform:scale(.97)}
html #splash .lg img,html #bwl img.lg,html #onb-card>div:first-child.flex img{border-radius:22%!important}
html header .wordmark{font-family:var(--display);font-weight:800;font-size:1.4rem;letter-spacing:-.045em}
html[data-view-mode=mobile] header .wordmark{font-size:1.2rem}
html[data-view-mode=mobile] header .brand{gap:10px}
html #subbar{border:0!important;background:transparent;pointer-events:none}
html #subbar>div.max-w-6xl{width:calc(100% - 2*var(--gut));max-width:1120px!important;margin:0 auto;padding:12px 0 4px!important;height:auto!important;pointer-events:auto}
html[data-view-mode=mobile] #subbar>div.max-w-6xl{padding:12px 0 4px!important}
html #subbar nav[role=tablist]{margin-left:0!important;height:auto;padding:4px;border-radius:999px;background:var(--glass);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);box-shadow:var(--hi),0 0 0 1px var(--hair)}
html .tab{height:40px;padding:0 22px;border-radius:999px;font-weight:600;font-size:15px}
html .pill-ind{background:var(--paper-2)!important;border-radius:999px!important;top:4px!important;height:calc(100% - 8px)!important;box-shadow:var(--hi),0 6px 16px -8px rgba(6,60,70,.4)}
html .sec-sw{padding:4px;gap:4px;border-radius:999px;background:var(--shell);box-shadow:inset 0 0 0 1px var(--hair)}
html .sec-sw button{height:40px;border-radius:999px;font-weight:600;transition:background .5s var(--ease),color .5s var(--ease),transform .5s var(--ease)}
html .sec-sw button[aria-pressed=true]{background:var(--ink);color:var(--paper);box-shadow:0 8px 18px -8px rgba(6,82,92,.6)}
html[data-view-mode=mobile] .sec-m{background:var(--glass);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px)}
html[data-view-mode=mobile] #m-subtabs{border-radius:999px!important;background:var(--shell)!important;box-shadow:inset 0 0 0 1px var(--hair)!important;padding:4px!important;gap:4px!important}
html #m-subtabs button{border-radius:999px;min-height:42px;font-weight:600;font-size:14px}
html[data-view-mode=mobile] header.sticky>div.max-w-6xl{height:58px;margin-top:10px!important}
html[data-view-mode=mobile] .sec-sw button{height:38px}
html[data-view-mode=mobile]{--header-h:calc(4rem + 70px)}
html #msub-pill{background:var(--paper-2)!important;border-radius:999px!important;top:4px!important;height:calc(100% - 8px)!important;box-shadow:var(--hi),0 6px 16px -8px rgba(6,60,70,.4)}

/* bottom bar on phones: a floating island, not an edge-to-edge strip */
html[data-view-mode=mobile] #bnav{left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));width:auto;padding:6px;gap:4px;border-radius:999px;border:0;
  background:var(--glass);-webkit-backdrop-filter:blur(22px) saturate(1.5);backdrop-filter:blur(22px) saturate(1.5);box-shadow:var(--hi),0 0 0 1px var(--hair),var(--lift)}
html[data-frame] #bnav{left:50%;right:auto;width:min(396px,calc(100% - 24px));transform:translateX(-50%)}
html #bnav button{height:54px;border-radius:999px;font-size:12.5px;font-weight:600;transition:background .5s var(--ease),color .5s var(--ease),transform .5s var(--ease)}
html #bnav button:active{transform:scale(.96)}
html #bnav button[aria-current=page],html[data-theme=dark] #bnav button[aria-current=page]{background:var(--ink);color:var(--paper)}
html[data-view-mode=mobile] #toast{bottom:calc(96px + env(safe-area-inset-bottom))}

/* ---- controls: pills with real press physics ---- */
html .btn{height:44px;padding:0 22px;border-radius:999px;font-weight:600;font-size:15px;transition:transform .5s var(--ease),background .4s var(--ease),color .4s var(--ease)}
html .btn:active{transform:scale(.97)}
html .btn-sm{height:38px;padding:0 18px}
html .btn-icon{width:44px;padding:0}html .btn-sm.btn-icon{width:38px}
html .btn-primary{background:var(--ink);color:var(--paper);box-shadow:0 10px 20px -10px rgba(6,82,92,.55)}
html .btn-secondary{background:var(--tint);color:var(--ink);box-shadow:inset 0 0 0 1px var(--hair)}
html .btn-secondary:hover{background:color-mix(in oklab,var(--ink) 11%,var(--paper-2))}
html .btn-secondary[aria-pressed=true]{background:var(--ink);color:var(--paper)}
html .mk{border-radius:999px;font-weight:700}
html .field,html #drawer .field,html #xmodal .field,html #onb .field,html #onb input.field,html #onb select.field,html #onb textarea.field{
  border-radius:14px;background:var(--tint);box-shadow:inset 0 0 0 1px var(--hair);transition:box-shadow .4s var(--ease),background .4s var(--ease)}
html .field:focus,html #drawer .field:focus,html #xmodal .field:focus,html #onb .field:focus{outline:none;box-shadow:inset 0 0 0 2px var(--ink);background:var(--paper-2)}
html[data-theme=dark] .field,html[data-theme=dark] #drawer .field,html[data-theme=dark] #xmodal .field,html[data-theme=dark] #onb .field{background:var(--paper-3)}
html .alert{border-radius:20px}
html #warning-banner-container{width:calc(100% - 2*var(--gut));max-width:1680px;margin:18px auto 0;border-radius:26px;overflow:hidden;
  box-shadow:0 0 0 var(--ring) var(--shell),0 0 0 calc(var(--ring) + 1px) var(--hair),var(--lift)}
html #warning-banner-container:empty{display:none}
html #warning-banner-container>*{padding:16px clamp(18px,2.4vw,28px)!important;max-width:none!important;margin:0!important}
html[data-view-mode=mobile] #warning-banner-container{order:0}
html #toast .alert{border-radius:24px;box-shadow:var(--lift)}
html #lecture-list-container>div.flex.items-center.gap-3{background:var(--tint)!important;border-radius:18px}
html #strip button,html #month button{border-radius:16px}
html[data-view-mode=mobile] #lecture-list-container>div.flex.items-center.gap-3{flex-wrap:wrap;row-gap:12px;padding:16px!important}
html[data-view-mode=mobile] #lecture-list-container>div.flex.items-center.gap-3>.min-w-0.flex-1{flex:1 1 calc(100% - 28px)}
html[data-view-mode=mobile] #lecture-list-container>div.flex.items-center.gap-3>div.flex.gap-1\.5{flex:1 1 100%;gap:10px}
html[data-view-mode=mobile] #lecture-list-container>div.flex.items-center.gap-3>div.flex.gap-1\.5 .mk{flex:1;width:auto;height:46px}
html .is-sel{box-shadow:0 12px 22px -12px rgba(6,82,92,.7)}
html #heat [data-heat]{border-radius:6px}
html #agrid .relative.h-3{border-radius:999px}
html #agrid .relative.h-3>div:first-child{border-radius:999px}

/* ---- sheets and dialogs ---- */
html #drawer,html #xmodal{border-radius:32px!important;background:var(--paper-2)!important;
  box-shadow:var(--hi),0 0 0 var(--ring) var(--shell),0 0 0 calc(var(--ring) + 1px) var(--hair),0 40px 90px -30px rgba(2,30,36,.5)!important}
html #customizer{border-radius:26px!important;background:var(--paper-2)!important;box-shadow:var(--hi),0 0 0 1px var(--hair),var(--lift)!important}
html .scrim{-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
html #ace-tip{border-radius:16px!important;box-shadow:var(--lift)}
html .mv-way{border-radius:22px}
html .ex-chip,html .ex-main{border-radius:14px}

/* ---- setup and welcome screens ---- */
html #onb-card button[data-act=ob][class*=text-left]{border-radius:26px;box-shadow:var(--hi),0 0 0 var(--ring) var(--shell),0 0 0 calc(var(--ring) + 1px) var(--hair)}
html #onb details,html #onb [class*="border-zinc"]{border-radius:18px}
html #onb h2,html #bwl h2{font-family:var(--display);font-weight:800;letter-spacing:-.05em}
html #bwl .btn2{border-radius:999px;font-family:var(--display);font-weight:600}
html #bwl input,html #bwl .fc{border-radius:18px}
html #splash .wm b{font-family:var(--display);font-weight:800}

/* ---- motion: content settles in on scroll; nothing appears all at once ---- */
html #view-home>*,html #view-log>*,html #view-analytics>*,html #view-expenses>*,html #view-assignments>*,html #agrid>.grid-stack-item>.grid-stack-item-content{animation:none!important}
html.js-rv .rv{opacity:0;transform:translate3d(0,26px,0);transition:opacity .9s var(--ease),transform .9s var(--ease);transition-delay:calc(var(--rv-i,0)*70ms)}
html.js-rv .rv.rv-in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){html.js-rv .rv{opacity:1;transform:none;transition:none}html .btn,html .btn-hero,html .btn-hero .ico{transition:none}}
'''

# ---- H5. charts: professional light-mode look (slim rounded bars, pill labels, no collisions, calm fills) ----
t = rep(t, "ly=p.y-14<a.top+12?p.y+28:p.y-14;ctx.fillText(d0.data[i]+'%',lx,ly)", "ly=p.y-14<a.top+12?p.y+28:p.y-14;if(Number.isFinite(ty)&&Math.abs(ly-(ty-7))<24)ly=p.y>ty?p.y+28:p.y-30;ctx.fillText(d0.data[i]+'%',lx,ly)", label='ch end label')
t = rep(t, "backgroundColor:barFill,borderWidth:0,borderRadius:0,borderSkipped:false,maxBarThickness:24,barPercentage:.72", "backgroundColor:barFill,borderWidth:0,borderRadius:7,borderSkipped:false,maxBarThickness:14,barPercentage:.6", label='ch bars')
t = rep(t, "const h=b.height||22;ctx.fillRect(a.left,b.y-h/2,a.right-a.left,h)", "const h=14;ctx.beginPath();ctx.roundRect(a.left,b.y-h/2,a.right-a.left,h,7);ctx.fill()", label='ch tracks')
t = rep(t, "x.fillStyle=k.hi;x.fillRect(px,py,w,hh);x.fillStyle=C.bg;", "x.fillStyle=k.hi;x.beginPath();x.roundRect(px,py,w,hh,hh/2);x.fill();x.fillStyle=k.hi===C.warn?'#26190a':C.bg;", label='ch pills')
t = rep(t, "ticks:{stepSize:1,precision:0,padding:8,color:C.dim,", "ticks:{stepSize:1,precision:0,padding:8,color:C.dim,maxRotation:0,minRotation:0,autoSkip:true,maxTicksLimit:7,", label='ch ticks')
t = rep(t, "const AG_RGB='16,185,129';", "const AG_RGB='47,148,103';", label='ch area')
t = rep(t, "?C.warn:C.text)", "?C.warn:C.info)", label='ch daily bars')

CSS = CSS.replace('</style>', HV_CSS + '</style>', 1)
