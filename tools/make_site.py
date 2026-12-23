"""Assemble the folder you upload to Cloudflare Pages: site/
Run after `python3 tools/build.py`.   Usage: python3 tools/make_site.py
Bump CACHE below whenever you upload a new version, so phones pick up the update."""
import json, os, shutil

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(HERE, 'site')
CACHE = 'bunkwise-2026-12-23a'

os.makedirs(SITE, exist_ok=True)
shutil.copyfile(os.path.join(HERE, 'dist', 'Bunk_Wise.html'), os.path.join(SITE, 'index.html'))

# icons come from the logo (assets/logo_v4_512.png)
from PIL import Image
logo = Image.open(os.path.join(HERE, 'assets', 'logo_v4_512.png')).convert('RGB')
for size, name in [(192, 'icon-192.png'), (512, 'icon-512.png'), (180, 'apple-touch-icon.png')]:
    logo.resize((size, size), Image.LANCZOS).save(os.path.join(SITE, name), optimize=True)

manifest = {
    'name': 'Bunk Wise', 'short_name': 'Bunk Wise',
    'description': 'Track your class attendance and see how many classes you can still miss.',
    'start_url': './', 'scope': './', 'display': 'standalone', 'orientation': 'any',
    'background_color': '#f7f9f8', 'theme_color': '#f7f9f8',
    'icons': [
        {'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
        {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
        {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
    ],
}
json.dump(manifest, open(os.path.join(SITE, 'manifest.webmanifest'), 'w'), indent=2)

# offline: always try the network first so updates arrive, fall back to the saved copy with no signal
open(os.path.join(SITE, 'sw.js'), 'w').write(f"""const C='{CACHE}';
self.addEventListener('install',e=>{{e.waitUntil(caches.open(C).then(c=>c.addAll(['./','manifest.webmanifest','icon-192.png','icon-512.png'])));self.skipWaiting()}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  if(r.mode==='navigate'){{e.respondWith(fetch(r).then(res=>{{if(res.ok){{const cp=res.clone();caches.open(C).then(c=>c.put('./',cp))}}return res}}).catch(()=>caches.match('./')));return}}
  e.respondWith(caches.match(r).then(m=>m||fetch(r)))}});
""")

# Cloudflare Pages headers: never serve a stale page or worker; basic safety headers
open(os.path.join(SITE, '_headers'), 'w').write("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: no-referrer
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/
  Cache-Control: no-cache
/index.html
  Cache-Control: no-cache
/sw.js
  Cache-Control: no-cache
""")
# GitHub Pages: serve the files exactly as they are
open(os.path.join(SITE, '.nojekyll'), 'w').close()
for f in sorted(os.listdir(SITE)):
    print(f'{os.path.getsize(os.path.join(SITE, f)):>8}  {f}')
