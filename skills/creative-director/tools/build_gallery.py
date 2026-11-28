"""Build references/gallery.html (visual, clickable gallery) from references/gallery.md.

gallery.md stays the single source of truth. Re-run after every edit to it:
    py -I tools/build_gallery.py
Demo clips are mapped in DEMOS below (path relative to references/, optional [start, end] seconds).
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REF = HERE.parent / "references"
MD = REF / "gallery.md"
OUT = REF / "gallery.html"

GENRES = "../../../3 - Make From Scratch/explainer-genres/samples/"


def fx(n):
    # One 4 s clip per effect, cut from the FxDemo composition (viral-edit-01), so no seeking is needed.
    return [f"gallery-media/fx{n:02d}.mp4"]


DEMOS = {f"FX{n:02d}": fx(n) for n in range(1, 17)}
DEMOS.update({
    "GN1": [GENRES + "count-stack.mp4"], "GN2": [GENRES + "toon-3d.mp4"],
    "GN3": [GENRES + "line-metaphor.mp4"], "GN4": [GENRES + "hard-hat-cartoon.mp4"],
    "GN5": [GENRES + "night-route.mp4"], "GN6": [GENRES + "hockey-stick.mp4"],
    "GN7": [GENRES + "dither-reveal.mp4"], "GN8": [GENRES + "six-up.mp4"],
    "DT3": [GENRES + "hockey-stick.mp4"], "DT4": [GENRES + "count-stack.mp4"],
    "DT5": fx(3), "TR3": fx(13), "TR6": fx(2),
    "TR4": [GENRES + "dither-reveal.mp4"], "TR5": [GENRES + "dither-reveal.mp4"],
})


def clean(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("**", "").replace("`", "")
    return s.strip()


def parse(md):
    sections, cur, header = [], None, None
    for line in md.splitlines():
        m = re.match(r"^## (\w+) · (.+)$", line)
        if m:
            cur = {"key": m.group(1), "title": clean(m.group(2)), "intro": [], "items": []}
            sections.append(cur)
            header = None
            continue
        if line.startswith("## "):
            cur = None
            continue
        if cur is None:
            continue
        if line.startswith("|"):
            cells = [clean(c) for c in line.strip().strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            if header is None:
                header = cells
                continue
            item = {"code": cells[0], "name": cells[1] if len(cells) > 1 else "",
                    "fields": [[h, v] for h, v in zip(header[2:], cells[2:]) if v and v != "—"]}
            d = DEMOS.get(item["code"])
            if d and (REF / d[0]).exists():
                item["demo"] = d
            cur["items"].append(item)
        elif cur["key"] == "MV" and " · " in line:
            for name in line.split(" · "):
                name = clean(name).rstrip(".")
                if name:
                    cur["items"].append({"code": "MV", "name": name, "fields": []})
        elif line.strip() and not cur["items"]:
            cur["intro"].append(clean(line))
    for s in sections:
        if s["key"] == "MV":
            for i, it in enumerate(s["items"], 1):
                it["code"] = f"MV{i}"
    return sections


HF_REG = REF.parent.parent.parent / "4 - Engines" / "hyperframes" / "registry"
HF_REL = "../../../4 - Engines/hyperframes/registry/"


def size_of(html_path):
    try:
        txt = html_path.read_text(encoding="utf-8", errors="ignore")[:20000]
    except OSError:
        return 1920, 1080
    w = re.search(r'data-width="(\d+)"', txt)
    h = re.search(r'data-height="(\d+)"', txt)
    return (int(w.group(1)), int(h.group(1))) if w and h else (1920, 1080)


def hf_section():
    """Whole HyperFrames registry: hosted preview video when it has one, else its own page played live."""
    items = []
    for f in sorted(HF_REG.glob("*/*/registry-item.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        kind = d["type"].split(":")[1]
        if kind == "example":
            continue
        folder = f.parent
        html_files = [x["path"] for x in d.get("files", []) if x["path"].endswith(".html")]
        page = "demo.html" if (folder / "demo.html").exists() else (html_files[0] if html_files else None)
        dims = d.get("dimensions") or {}
        w, h = (dims.get("width"), dims.get("height")) if dims.get("width") else size_of(folder / page) if page else (1920, 1080)
        tag = (d.get("tags") or ["other"])[0]
        shape = "9:16" if h > w else "1:1" if h == w else "16:9"
        it = {"code": "HF-" + d["name"], "name": d.get("title") or d["name"],
              "group": f"{kind}s · {tag}", "aspect": f"{w}/{h}",
              "fields": [["What it is", d.get("description", "")], ["Kind", f"HyperFrames {kind} · {tag}"],
                         ["Frame", f"{w}×{h} ({shape})"]],
              "tags": " ".join(d.get("tags", []))}
        pv = d.get("preview") or {}
        if pv.get("video"):
            it["hosted"] = [pv["video"], pv.get("poster", "")]
        elif page:
            rel = folder.relative_to(HF_REG).as_posix()
            it["live"] = [HF_REL + rel + "/" + page, w, h]
        items.append(it)
    count = {}
    for it in items:
        count[it["group"]] = count.get(it["group"], 0) + 1
    items.sort(key=lambda i: (i["group"].split(" ")[0], -count[i["group"]], i["group"], i["name"]))
    return {"key": "HF", "title": "HyperFrames library (every block and component)",
            "intro": ["Engine HF. Generated from 4 - Engines/hyperframes/registry, so it is always complete. "
                      "Most are 16:9: in a 9:16 reel they need a reframe (reel-export) or a port. "
                      "Hover: hosted preview plays, or the item's own page runs live (needs the local server)."],
            "items": items}


PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Studio Gallery</title>
<style>
:root{--bg:#f6f4ee;--card:#fff;--ink:#14213d;--mute:#5c6577;--line:#e3dfd3;--navy:#14213d;--gold:#d4a017;--goldsoft:#fbf1d3;--pick:#14213d}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0d1424;--card:#16203a;--ink:#eef1f7;--mute:#9aa6bd;--line:#26324f;--goldsoft:#3a3115;--pick:#d4a017}}
:root[data-theme="dark"]{--bg:#0d1424;--card:#16203a;--ink:#eef1f7;--mute:#9aa6bd;--line:#26324f;--goldsoft:#3a3115;--pick:#d4a017}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif}
header{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:14px 16px 10px}
.top{display:flex;gap:12px;align-items:center;flex-wrap:wrap;max-width:1280px;margin:0 auto}
h1{font-size:20px;margin:0;letter-spacing:-.01em}h1 b{color:var(--gold)}
input[type=search]{flex:1;min-width:180px;padding:8px 12px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);font:inherit}
label.chk{font-size:13px;color:var(--mute);display:flex;gap:6px;align-items:center}
.chips{display:flex;gap:6px;flex-wrap:wrap;max-width:1280px;margin:10px auto 0}
@media (max-width:900px){.chips{flex-wrap:nowrap;overflow-x:auto;padding-bottom:4px;scrollbar-width:thin}.chip{flex:none}}
.nodemo .badge{display:none}
.chip{border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;padding:4px 10px;font:600 12px system-ui;cursor:pointer}
.chip[aria-pressed=true]{background:var(--navy);color:#fff;border-color:var(--navy)}
main{max-width:1280px;margin:0 auto;padding:8px 16px 120px}
section h2{font-size:17px;margin:28px 0 2px}section h2 span{color:var(--gold);margin-right:6px}
.intro{color:var(--mute);font-size:13px;margin:0 0 12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;cursor:pointer;display:flex;flex-direction:column;transition:transform .12s,box-shadow .12s}
.card:hover{transform:translateY(-2px);box-shadow:0 6px 18px rgba(20,33,61,.12)}
.card.picked{outline:3px solid var(--gold);outline-offset:-3px}
.media{aspect-ratio:9/16;background:#0d1424;position:relative;display:flex;align-items:center;justify-content:center}
.media video{width:100%;height:100%;object-fit:contain;display:block}
.media .none{color:#7f8aa3;font-size:12px;text-align:center;padding:12px}
.media .big{font:800 34px system-ui;color:var(--gold);letter-spacing:-.02em}
.nodemo .media{aspect-ratio:auto;height:86px}
.badge{position:absolute;top:8px;left:8px;background:rgba(13,20,36,.85);color:#fff;font:700 11px ui-monospace,monospace;padding:3px 7px;border-radius:6px}
.tick{position:absolute;top:8px;right:8px;width:24px;height:24px;border-radius:50%;background:var(--gold);color:var(--navy);font:800 14px system-ui;display:none;align-items:center;justify-content:center}
.picked .tick{display:flex}
.body{padding:10px 12px 12px}.name{font-weight:700;margin:0 0 4px}
.f{font-size:12.5px;color:var(--mute);margin:2px 0}.f b{color:var(--ink);font-weight:600}
.bar{position:fixed;left:0;right:0;bottom:0;background:var(--navy);color:#fff;padding:12px 16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;z-index:6}
.bar code{flex:1;min-width:0;overflow-wrap:anywhere;font:600 13px ui-monospace,monospace;color:var(--gold)}
.bar button{border:0;border-radius:8px;padding:8px 14px;font:700 13px system-ui;cursor:pointer;background:var(--gold);color:var(--navy)}
.bar button.ghost{background:transparent;color:#fff;border:1px solid #ffffff55}
.hide{display:none!important}
.grid h3{grid-column:1/-1;margin:14px 0 0;font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--mute)}
.media iframe{position:absolute;left:0;top:0;border:0;transform-origin:0 0;pointer-events:none;background:#fff}
.media{overflow:hidden}
section[data-key=HF] .grid{grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr))}
.live-hint{position:absolute;bottom:8px;right:8px;background:var(--gold);color:var(--navy);font:700 10px system-ui;padding:3px 7px;border-radius:6px}
.media img.poster{width:100%;height:100%;object-fit:contain}
</style></head><body>
<header><div class="top">
<h1>Studio <b>Gallery</b></h1>
<input type="search" id="q" placeholder="Search name, use, engine…  (e.g. number, list, 3D)">
<label class="chk"><input type="checkbox" id="demoOnly"> with demo only</label>
<button class="chip" id="theme" aria-pressed="false">◐ theme</button>
</div><div class="chips" id="chips"></div></header>
<main id="main"></main>
<div class="bar"><span>Picks:</span><code id="picks">click cards to pick</code>
<button id="copy">Copy codes</button><button class="ghost" id="clear">Clear</button></div>
<script>
const DATA = __DATA__;
const store = {get(k){try{return localStorage.getItem(k)}catch(e){return null}}, set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
let picks = (store.get('gal-picks')||'').split(',').filter(Boolean);
let active = 'ALL';
const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const main = document.getElementById('main'), chips = document.getElementById('chips');
function chip(key, label){const b=document.createElement('button');b.className='chip';b.textContent=label;b.dataset.key=key;b.onclick=()=>{active=key;render()};chips.appendChild(b)}
chip('ALL','All');DATA.forEach(s=>chip(s.key,s.key+' · '+s.title.replace(/\s*\(.*\)$/,'')));
DATA.forEach(s=>{
  const sec=document.createElement('section');sec.dataset.key=s.key;
  sec.innerHTML=`<h2><span>${esc(s.key)}</span>${esc(s.title)}</h2>`+(s.intro.length?`<p class="intro">${esc(s.intro.join(' '))}</p>`:'');
  const g=document.createElement('div');g.className='grid';let lastGroup=null;
  s.items.forEach(it=>{
    if(it.group&&it.group!==lastGroup){lastGroup=it.group;const h=document.createElement('h3');h.textContent=it.group;h.dataset.group=it.group;g.appendChild(h)}
    const has=it.demo||it.hosted||it.live;
    const c=document.createElement('div');c.className='card'+(has?'':' nodemo');c.dataset.code=it.code;if(it.group)c.dataset.group=it.group;
    c.dataset.text=(it.code+' '+it.name+' '+(it.tags||'')+' '+it.fields.map(f=>f.join(' ')).join(' ')).toLowerCase();
    let media;
    if(it.demo){const [src,a,b]=it.demo;media=`<video muted playsinline preload="metadata" src="${encodeURI(src)}${a!=null?'#t='+a+','+b:''}" data-a="${a??''}" data-b="${b??''}"></video>`}
    else if(it.hosted){const [src,poster]=it.hosted;media=`<video muted playsinline loop preload="none" poster="${esc(poster)}" src="${esc(src)}"></video>`}
    else if(it.live){media=`<div class="big">${esc(it.code.replace(/^HF-/,''))}</div><span class="live-hint">LIVE on hover</span>`}
    else media=`<div class="big">${esc(it.code)}</div>`;
    c.innerHTML=`<div class="media"${it.aspect?` style="aspect-ratio:${it.aspect}"`:''}>${media}<span class="badge">${esc(it.code)}</span><span class="tick">✓</span></div>
      <div class="body"><p class="name">${esc(it.name)}</p>${it.fields.map(([h,v])=>`<p class="f"><b>${esc(h)}:</b> ${esc(v)}</p>`).join('')}</div>`;
    if(it.live){const big=c.querySelector('.big');big.style.fontSize='16px';big.style.padding='0 12px';big.style.textAlign='center';
      const box=c.querySelector('.media');let f=null;
      c.addEventListener('mouseenter',()=>{if(f)return;const [src,w,h]=it.live;f=document.createElement('iframe');
        f.width=w;f.height=h;f.loading='eager';f.setAttribute('tabindex','-1');f.src=encodeURI(src);
        f.style.transform=`scale(${box.clientWidth/w})`;box.appendChild(f);
        f.addEventListener('load',()=>{const t0=performance.now();const tick=()=>{if(!f||!f.isConnected)return;
          try{const tls=f.contentWindow.__timelines||{};for(const k in tls){const tl=tls[k];const d=tl.duration()||1;tl.pause();tl.time(((performance.now()-t0)/1000)%d)}}catch(e){return}
          requestAnimationFrame(tick)};tick()})});
      c.addEventListener('mouseleave',()=>{if(f){f.remove();f=null}});}
    const v=c.querySelector('video');
    if(v&&it.hosted){c.addEventListener('mouseenter',()=>{v.play().catch(()=>{})});c.addEventListener('mouseleave',()=>{v.pause()})}
    else if(v){const a=+v.dataset.a||0,b=v.dataset.b?+v.dataset.b:null;
      const home=()=>{if(v.currentTime<a||(b!=null&&v.currentTime>=b))v.currentTime=a};
      v.addEventListener('loadedmetadata',home);
      v.addEventListener('timeupdate',()=>{if(b!=null&&v.currentTime>=b)v.currentTime=a});
      v.addEventListener('ended',()=>{v.currentTime=a;v.play()});
      c.addEventListener('mouseenter',()=>{home();v.play().catch(()=>{})});
      c.addEventListener('mouseleave',()=>{v.pause()});}
    c.onclick=()=>{const i=picks.indexOf(it.code);i<0?picks.push(it.code):picks.splice(i,1);store.set('gal-picks',picks.join(','));render()};
    g.appendChild(c)});
  sec.appendChild(g);main.appendChild(sec)});
function render(){
  const q=document.getElementById('q').value.trim().toLowerCase(),demo=document.getElementById('demoOnly').checked;
  chips.querySelectorAll('.chip').forEach(b=>b.setAttribute('aria-pressed',b.dataset.key===active));
  main.querySelectorAll('section').forEach(sec=>{let n=0;
    const groups={};
    sec.querySelectorAll('.card').forEach(c=>{const ok=(!q||c.dataset.text.includes(q))&&(!demo||!c.classList.contains('nodemo'));c.classList.toggle('hide',!ok);c.classList.toggle('picked',picks.includes(c.dataset.code));if(ok){n++;if(c.dataset.group)groups[c.dataset.group]=1}});
    sec.querySelectorAll('h3[data-group]').forEach(h=>h.classList.toggle('hide',!groups[h.dataset.group]));
    sec.classList.toggle('hide',(active!=='ALL'&&sec.dataset.key!==active)||n===0)});
  document.getElementById('picks').textContent=picks.length?picks.join(', '):'click cards to pick'}
document.getElementById('q').oninput=render;document.getElementById('demoOnly').onchange=render;
document.getElementById('clear').onclick=()=>{picks=[];store.set('gal-picks','');render()};
document.getElementById('copy').onclick=async e=>{const t=picks.join(', ');try{await navigator.clipboard.writeText(t);e.target.textContent='Copied ✓'}catch(_){prompt('Copy your picks:',t)}setTimeout(()=>e.target.textContent='Copy codes',1400)};
const th=document.getElementById('theme');const saved=store.get('gal-theme');if(saved)document.documentElement.dataset.theme=saved;
th.onclick=()=>{const dark=matchMedia('(prefers-color-scheme: dark)').matches;const cur=document.documentElement.dataset.theme||(dark?'dark':'light');const nx=cur==='dark'?'light':'dark';document.documentElement.dataset.theme=nx;store.set('gal-theme',nx)};
render();
</script></body></html>
"""


def main():
    sections = parse(MD.read_text(encoding="utf-8"))
    sections = [s for s in sections if s["key"] != "HF"] + [hf_section()]
    data = json.dumps(sections, ensure_ascii=False).replace("</", "<\\/")
    OUT.write_text(PAGE.replace("__DATA__", data), encoding="utf-8")
    n = sum(len(s["items"]) for s in sections)
    d = sum(1 for s in sections for i in s["items"] if "demo" in i or "hosted" in i or "live" in i)
    missing = sorted({v[0] for v in DEMOS.values() if not (REF / v[0]).exists()})
    print(f"{OUT.name}: {len(sections)} sections, {n} items, {d} with demo")
    for m in missing:
        print("missing demo file:", m)


if __name__ == "__main__":
    main()
