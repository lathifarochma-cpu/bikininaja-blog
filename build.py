#!/usr/bin/env python3
"""
Mesin blog BikininAja (blog.bikininaja.com).
Membaca artikel/*.md (dengan front matter), menghasilkan situs statis di _site/.

Pakai:
  python build.py              -> hanya artikel status "terbit" yang tanggalnya sudah lewat (mode produksi)
  python build.py --preview    -> sertakan draf dan tanggal mendatang (hanya untuk dilihat sendiri)

Artikel yang tidak lolos cek mutu (error) TIDAK diterbitkan dan dilaporkan di log.
"""
import re, sys, shutil, html, json, math
from datetime import datetime, timezone, timedelta
from pathlib import Path
import markdown

ROOT = Path(__file__).parent
SRC = ROOT / "artikel"
OUT = ROOT / "_site"
BASE = "https://blog.bikininaja.com"
MAIN = "https://bikininaja.com"
BRAND = "BikininAja"
TAGLINE = "Jasa bikin website, aplikasi, dan game"
WIB = timezone(timedelta(hours=7))
PER_PAGE = 12
PREVIEW = "--preview" in sys.argv
MONTHS = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]

def esc(s): return html.escape(str(s), quote=True)
def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s
def tgl_id(d): return f"{d.day} {MONTHS[d.month-1]} {d.year}"

# ---------- baca artikel ----------
def parse(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if not m: raise ValueError("front matter (--- ... ---) tidak ditemukan")
    meta = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.strip().startswith("#"): continue
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, m.group(2).strip()

def to_dt(s):
    s = s.strip()
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try: return datetime.strptime(s, fmt).replace(tzinfo=WIB)
        except ValueError: pass
    raise ValueError(f"format tanggal salah: {s} (pakai YYYY-MM-DD atau YYYY-MM-DD HH:MM)")

def words(text): return len(re.findall(r"\w+", re.sub(r"[#*_>`|\-\[\]()!]", " ", text)))

def lint(meta, body, slug):
    errs, warns = [], []
    for f in ("judul", "ringkas", "tanggal", "kategori", "kata_kunci"):
        if not meta.get(f): errs.append(f"field '{f}' kosong")
    j, r, kw = meta.get("judul", ""), meta.get("ringkas", ""), meta.get("kata_kunci", "").lower()
    if len(j) > 60: errs.append(f"judul {len(j)} karakter (maks 60)")
    if r and not (70 <= len(r) <= 155): errs.append(f"ringkas {len(r)} karakter (harus 70-155)")
    if not re.search(r"^##\s", body, re.M): errs.append("tidak ada subjudul H2")
    if re.search(r"^#\s", body, re.M): errs.append("jangan pakai H1 di isi (judul sudah jadi H1)")
    for alt in re.findall(r"!\[(.*?)\]\(", body):
        if not alt.strip(): errs.append("ada gambar tanpa teks alt")
    n = words(body)
    if n < 700: errs.append(f"hanya {n} kata (minimal 700 agar bermanfaat)")
    first = " ".join(body.split("\n\n")[:2]).lower()
    if kw:
        if kw not in j.lower(): warns.append("kata kunci utama tidak ada di judul")
        if kw not in first: warns.append("kata kunci utama tidak ada di dua paragraf pertama")
        if slugify(kw).split("-")[0] not in slug: warns.append("slug tidak memuat kata kunci utama")
    if not re.search(r"\]\((https?://bikininaja\.com|/)", body): warns.append("belum ada tautan internal ke bikininaja.com atau artikel lain")
    if not re.search(r"\]\(https?://(?!bikininaja\.com|blog\.bikininaja\.com)", body): warns.append("belum ada tautan sumber luar")
    if len(re.findall(re.escape(kw), body.lower())) > max(8, n // 80) and kw: warns.append("kata kunci utama terlalu sering (kesan dijejali)")
    return errs, warns, n

def load():
    arts, skipped = [], []
    now = datetime.now(WIB)
    slugs = {}
    for p in sorted(SRC.glob("*.md")):
        try:
            meta, body = parse(p)
            slug = meta.get("slug") or slugify(p.stem)
            status = meta.get("status", "draf").lower()
            dt = to_dt(meta["tanggal"]) if meta.get("tanggal") else None
            errs, warns, n = lint(meta, body, slug)
            if slug in slugs: errs.append(f"slug ganda dengan {slugs[slug]}")
            slugs[slug] = p.name
            live = status == "terbit" and dt and dt <= now
            if not live and not PREVIEW:
                skipped.append((p.name, "belum tayang" if status == "terbit" else "status draf")); continue
            if errs and status == "terbit":
                skipped.append((p.name, "GAGAL CEK MUTU: " + "; ".join(errs))); continue
            if errs and PREVIEW: print(f"[cek mutu] {p.name}: " + "; ".join(errs))
            for w in warns: print(f"[saran] {p.name}: {w}")
            if dt is None: continue
            upd = to_dt(meta["diperbarui"]) if meta.get("diperbarui") else dt
            arts.append(dict(meta=meta, body=body, slug=slug, dt=dt, upd=upd, n=n, file=p.name))
        except Exception as e:
            skipped.append((p.name, f"GAGAL: {e}"))
    arts.sort(key=lambda a: a["dt"], reverse=True)
    return arts, skipped

# ---------- render ----------
CSS = """:root{--navy:#0F1B3D;--or:#FF8A2B;--bl:#2F6BFF;--bg:#FAF6F0;--card:#fff;--tx:#1b2440;--mut:#5b6580;--line:#e6e0d6}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:17px/1.75 'Plus Jakarta Sans',system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--tx);background:var(--bg);-webkit-font-smoothing:antialiased}
a{color:var(--bl)}img{max-width:100%;height:auto;border-radius:12px}
.wrap{max-width:1100px;margin:0 auto;padding:0 20px}
header.top{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:5}
header.top .wrap{display:flex;align-items:center;gap:20px;height:64px}
header.top img{height:36px;width:auto;border-radius:0;display:block}
header.top nav{margin-left:auto;display:flex;gap:18px;align-items:center;font-size:14.5px}.burger{display:none;margin-left:auto;background:none;border:1px solid var(--line);border-radius:10px;width:44px;height:44px;padding:0;cursor:pointer;flex-direction:column;justify-content:center;align-items:center;gap:5px}.burger span{display:block;width:20px;height:2px;background:var(--navy);border-radius:2px}
header.top nav a.cur{color:var(--navy);font-weight:700}header.top nav a{color:var(--mut);text-decoration:none;font-weight:500}header.top nav a:hover{color:var(--navy)}header.top nav a.btn{color:#fff}
.btn{display:inline-block;background:var(--or);color:#fff!important;font-weight:700;border-radius:10px;padding:10px 16px;text-decoration:none;font-size:15px}
.hero{padding:48px 0 12px}.hero h1{font-size:clamp(30px,5vw,44px);line-height:1.15;margin:0 0 10px;color:var(--navy);letter-spacing:-.5px}
.hero p{margin:0;color:var(--mut);max-width:640px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px;padding:24px 0 8px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;display:flex;flex-direction:column;gap:8px;text-decoration:none;color:inherit;transition:.15s}
.card:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(15,27,61,.08)}
.card h2,.card h3{margin:0;font-size:20px;line-height:1.3;color:var(--navy)}
.card p{margin:0;color:var(--mut);font-size:15px;line-height:1.6}
.meta{font-size:13.5px;color:var(--mut);display:flex;gap:10px;flex-wrap:wrap}
.pill{background:#fff1e3;color:#b4520a;border-radius:99px;padding:2px 10px;font-weight:600;font-size:12.5px;text-decoration:none}
article{max-width:740px;margin:0 auto;padding:36px 20px 20px}
article h1{font-size:clamp(28px,4.6vw,40px);line-height:1.2;margin:10px 0 12px;color:var(--navy);letter-spacing:-.4px}
article h2{font-size:26px;line-height:1.3;margin:2em 0 .5em;color:var(--navy);scroll-margin-top:80px}
article h3{font-size:20px;margin:1.6em 0 .4em;color:var(--navy)}
article p,article li{margin:.8em 0}article ul,article ol{padding-left:1.3em}
article table{border-collapse:collapse;width:100%;font-size:15.5px;margin:1.2em 0;display:block;overflow-x:auto}
article th,article td{border:1px solid var(--line);padding:10px 12px;text-align:left}article th{background:#f3ece1}
article blockquote{border-left:4px solid var(--or);margin:1.2em 0;padding:.2em 1em;color:var(--mut);background:#fff;border-radius:0 10px 10px 0}
.lead{font-size:19px;color:var(--mut)}
.toc{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin:18px 0;font-size:15.5px}
.toc b{display:block;margin-bottom:4px;color:var(--navy)}.toc ol{margin:0;padding-left:1.2em}.toc li{margin:.25em 0}
.crumb{font-size:14px;color:var(--mut)}.crumb a{color:var(--mut)}
.cta{background:var(--navy);color:#fff;border-radius:18px;padding:26px;margin:36px 0;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.cta h3{color:#fff;margin:0 0 4px;font-size:21px}.cta p{margin:0;color:#c9d3f2}.cta div{flex:1;min-width:220px}
.rel{max-width:1100px;margin:0 auto;padding:10px 20px 20px}.rel h2{font-size:22px;color:var(--navy)}
.pager{display:flex;gap:10px;justify-content:center;padding:20px 0 40px}.pager a,.pager span{padding:8px 14px;border-radius:10px;border:1px solid var(--line);background:#fff;text-decoration:none;color:var(--navy);font-weight:600}
.pager span{background:var(--navy);color:#fff;border-color:var(--navy)}
footer{background:var(--navy);color:#c9d3f2;margin-top:40px;padding:30px 0;font-size:14.5px}footer a{color:#fff}
footer .wrap{display:flex;gap:16px;justify-content:space-between;flex-wrap:wrap}
@media(max-width:980px){.burger{display:flex}header.top nav{display:none;position:absolute;left:0;right:0;top:64px;background:#fff;border-bottom:1px solid var(--line);flex-direction:column;align-items:stretch;gap:0;padding:8px 20px 16px;margin:0;font-size:16px}header.top.open nav{display:flex}header.top nav a{padding:12px 0;border-bottom:1px solid var(--line)}header.top nav a.btn{margin-top:12px;text-align:center;border:0;padding:12px 16px}}
@media(max-width:640px){body{font-size:16.5px}.hero{padding-top:30px}}"""

def head(title, desc, canon, og_type="website", extra="", img=None):
    img = img or f"{BASE}/aset/og.png"
    return f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="{og_type}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{img}"><meta property="og:locale" content="id_ID"><meta property="og:site_name" content="{BRAND} Blog">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{img}">
<link rel="icon" type="image/png" href="/aset/favicon.png"><link rel="alternate" type="application/rss+xml" title="{BRAND} Blog" href="{BASE}/rss.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/aset/blog.css">{extra}</head><body>
<header class="top"><div class="wrap"><a href="{MAIN}/" aria-label="{BRAND}"><img src="/aset/logo-header.png" alt="{BRAND}" width="182" height="36"></a>
<button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
<nav id="mnav" aria-label="Menu utama"><a href="{MAIN}/#layanan">Layanan</a><a href="{MAIN}/#contoh">Contoh</a><a href="{MAIN}/jasa-iklan">Jasa iklan</a><a href="{MAIN}/studi-kasus">Studi kasus</a><a href="{MAIN}/faq">FAQ</a><a href="/" class="cur" aria-current="page">Blog</a><a href="{MAIN}/lacak">Lacak pesanan</a><a class="btn" href="{MAIN}/">Pesan sekarang</a></nav></div></header>
<script>document.getElementById('burger').addEventListener('click',function(){{var h=document.querySelector('header.top'),o=h.classList.toggle('open');this.setAttribute('aria-expanded',o)}})</script>"""

def foot():
    y = datetime.now(WIB).year
    return f"""<footer><div class="wrap"><div>© {y} {BRAND}. {TAGLINE}.</div><div><a href="{MAIN}/">bikininaja.com</a> · <a href="/rss.xml">RSS</a> · <a href="/sitemap.xml">Peta situs</a></div></div></footer></body></html>"""

def card(a, h="h2"):
    m = a["meta"]
    return f"""<a class="card" href="/{a['slug']}/"><div class="meta"><span class="pill">{esc(m['kategori'])}</span><span>{tgl_id(a['dt'])}</span><span>{max(1, round(a['n']/200))} menit baca</span></div><{h}>{esc(m['judul'])}</{h}><p>{esc(m['ringkas'])}</p></a>"""

def page_title(j): return j if len(j) > 47 else f"{j} | {BRAND}"

def render_body(body):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"], extension_configs={"toc": {"permalink": False, "toc_depth": "2"}})
    h = md.convert(body)
    toc_items = re.findall(r'<li><a href="#([^"]+)">(.*?)</a>', md.toc)
    h = re.sub(r'<img ', '<img loading="lazy" ', h)
    def ext(m):
        url = m.group(1)
        if re.match(r"https?://(?!(bikininaja\.com|blog\.bikininaja\.com))", url): return f'<a href="{url}" target="_blank" rel="noopener"'
        return m.group(0)
    h = re.sub(r'<a href="([^"]+)"', ext, h)
    return h, toc_items

def article_page(a, arts):
    m, slug = a["meta"], a["slug"]
    canon = f"{BASE}/{slug}/"
    h, toc = render_body(a["body"])
    toc_html = ""
    if len(toc) >= 3:
        toc_html = '<nav class="toc" aria-label="Daftar isi"><b>Isi artikel</b><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + "</ol></nav>"
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": m["judul"], "description": m["ringkas"],
           "datePublished": a["dt"].isoformat(), "dateModified": a["upd"].isoformat(), "inLanguage": "id-ID", "mainEntityOfPage": canon,
           "image": [f"{BASE}/aset/og.png"], "keywords": m.get("tag", ""), "articleSection": m["kategori"], "wordCount": a["n"],
           "author": {"@type": "Organization", "name": BRAND, "url": MAIN},
           "publisher": {"@type": "Organization", "name": BRAND, "logo": {"@type": "ImageObject", "url": f"{BASE}/aset/logo.png"}}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Blog", "item": BASE + "/"},
              {"@type": "ListItem", "position": 2, "name": m["kategori"], "item": f"{BASE}/kategori/{slugify(m['kategori'])}/"},
              {"@type": "ListItem", "position": 3, "name": m["judul"], "item": canon}]}]
    extra = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    tags = {t.strip().lower() for t in m.get("tag", "").split(",") if t.strip()}
    rel = [b for b in arts if b["slug"] != slug and (b["meta"]["kategori"] == m["kategori"] or tags & {t.strip().lower() for t in b["meta"].get("tag", "").split(",")})][:3]
    rel_html = ""
    if rel: rel_html = '<section class="rel"><h2>Baca juga</h2><div class="grid">' + "".join(card(b, "h3") for b in rel) + "</div></section>"
    upd = f' · diperbarui {tgl_id(a["upd"])}' if a["upd"].date() != a["dt"].date() else ""
    cta = f"""<aside class="cta"><div><h3>Mau dibikinin langsung?</h3><p>Ceritakan kebutuhanmu, kami kerjakan sampai jalan dan rawat setelahnya. Chat dulu, harga disesuaikan kebutuhanmu.</p></div><a class="btn" href="{MAIN}/">Pesan sekarang</a></aside>"""
    body = f"""{head(page_title(m['judul']), m['ringkas'], canon, 'article', extra)}
<article><p class="crumb"><a href="/">Blog</a> › <a href="/kategori/{slugify(m['kategori'])}/">{esc(m['kategori'])}</a></p>
<h1>{esc(m['judul'])}</h1><div class="meta"><span>{tgl_id(a['dt'])}{upd}</span><span>{max(1, round(a['n']/200))} menit baca</span><span>Oleh {BRAND}</span></div>
{toc_html}{h}{cta}</article>{rel_html}{foot()}"""
    return body

def list_page(arts, title, desc, canon_path, heading, sub, page=1, pages=1, base_path="/"):
    canon = BASE + canon_path
    lo = (page - 1) * PER_PAGE
    cards = "".join(card(a) for a in arts[lo:lo + PER_PAGE]) or "<p>Belum ada artikel.</p>"
    pager = ""
    if pages > 1:
        def link(i): return base_path if i == 1 else f"{base_path}halaman/{i}/"
        pager = '<div class="pager">' + "".join(f'<span>{i}</span>' if i == page else f'<a href="{link(i)}">{i}</a>' for i in range(1, pages + 1)) + "</div>"
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": f"{BRAND} Blog", "url": BASE + "/", "inLanguage": "id-ID", "publisher": {"@type": "Organization", "name": BRAND, "url": MAIN}}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if canon_path == "/" else ""
    return f"""{head(title, desc, canon, 'website', extra)}<main class="wrap"><div class="hero"><h1>{esc(heading)}</h1><p>{esc(sub)}</p></div>
<div class="grid">{cards}</div>{pager}</main>{foot()}"""

def write(path, content):
    p = OUT / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content, encoding="utf-8")

def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    for f in (ROOT / "aset").glob("*"): 
        (OUT / "aset").mkdir(exist_ok=True); shutil.copy(f, OUT / "aset" / f.name)
    (OUT / "aset" / "blog.css").write_text(CSS, encoding="utf-8")
    if (ROOT / "CNAME").exists(): shutil.copy(ROOT / "CNAME", OUT / "CNAME")
    arts, skipped = load()
    for a in arts: write(f"{a['slug']}/index.html", article_page(a, arts))
    pages = max(1, math.ceil(len(arts) / PER_PAGE))
    sub = "Panduan praktis seputar website, aplikasi, game, dan iklan digital untuk UMKM dan pemilik usaha."
    for i in range(1, pages + 1):
        t = f"Blog {BRAND}: panduan website, aplikasi, dan iklan" if i == 1 else f"Blog {BRAND}, halaman {i}"
        write("index.html" if i == 1 else f"halaman/{i}/index.html", list_page(arts, t, sub, "/" if i == 1 else f"/halaman/{i}/", f"Blog {BRAND}", sub, i, pages))
    cats = {}
    for a in arts: cats.setdefault(a["meta"]["kategori"], []).append(a)
    for c, items in cats.items():
        s = slugify(c)
        write(f"kategori/{s}/index.html", list_page(items, f"{c}: artikel {BRAND}", f"Kumpulan artikel {c} dari {BRAND}.", f"/kategori/{s}/", c, f"Semua artikel kategori {c}."))
    urls = [(BASE + "/", max((a["upd"] for a in arts), default=datetime.now(WIB)))] + [(f"{BASE}/{a['slug']}/", a["upd"]) for a in arts] + [(f"{BASE}/kategori/{slugify(c)}/", max(x["upd"] for x in v)) for c, v in cats.items()]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc><lastmod>{d.date().isoformat()}</lastmod></url>" for u, d in urls) + "</urlset>")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    items = "".join(f"<item><title>{esc(a['meta']['judul'])}</title><link>{BASE}/{a['slug']}/</link><guid>{BASE}/{a['slug']}/</guid><pubDate>{a['dt'].strftime('%a, %d %b %Y %H:%M:%S +0700')}</pubDate><description>{esc(a['meta']['ringkas'])}</description></item>" for a in arts[:30])
    write("rss.xml", f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{BRAND} Blog</title><link>{BASE}/</link><description>{esc(sub)}</description><language>id-ID</language>{items}</channel></rss>')
    write("404.html", head("Halaman tidak ditemukan | " + BRAND, "Halaman yang kamu cari tidak ada.", BASE + "/404.html") + '<main class="wrap"><div class="hero"><h1>Halaman tidak ditemukan</h1><p>Coba kembali ke <a href="/">daftar artikel</a>.</p></div></main>' + foot())
    print(f"\nTerbit: {len(arts)} artikel")
    for n, why in skipped: print(f"  dilewati: {n} ({why})")
    if any("GAGAL" in w for _, w in skipped): print("PERHATIAN: ada artikel yang gagal cek mutu, lihat daftar di atas.")

if __name__ == "__main__": main()
