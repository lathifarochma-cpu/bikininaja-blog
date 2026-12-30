"""Memberi tahu Bing dan mesin pencari lain (IndexNow) tentang halaman baru.
- Saat ada perubahan di repo (push): semua alamat di sitemap blog dan website utama.
- Saat jadwal rutin atau dijalankan manual: hanya artikel yang tayang dalam 9 jam terakhir
  (jadwal GitHub kadang telat beberapa jam, jadi jendelanya sengaja dibuat longgar).
Kalau gagal, blog tetap tayang seperti biasa.
"""
import datetime as dt, glob, json, os, re, urllib.request

KUNCI = "6656b9205cbc40359e0ed0bb0abeece8"
BLOG, UTAMA = "blog.bikininaja.com", "bikininaja.com"


def sitemap(host):
    req = urllib.request.Request(f"https://{host}/sitemap.xml", headers={"User-Agent": "BikininAja-IndexNow"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return re.findall(r"<loc>\s*([^<\s]+)", r.read().decode("utf-8"))


def baru_tayang(menit=540):
    kini = dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).replace(tzinfo=None)
    hasil = []
    for f in glob.glob("artikel/*.md"):
        kepala = open(f, encoding="utf-8").read().split("\n---\n", 1)[0]
        data = dict(re.findall(r"^(\w+):\s*(.*?)\s*$", kepala, re.M))
        if data.get("status") != "terbit":
            continue
        try:
            t = dt.datetime.strptime(data.get("tanggal", ""), "%Y-%m-%d %H:%M")
        except ValueError:
            continue
        if dt.timedelta(0) <= kini - t <= dt.timedelta(minutes=menit):
            hasil.append(f"https://{BLOG}/{data.get('slug') or os.path.basename(f)[:-3]}/")
    return hasil


def kirim(host, daftar):
    if not daftar:
        print(host, "tidak ada yang baru")
        return
    isi = json.dumps({"host": host, "key": KUNCI, "keyLocation": f"https://{host}/{KUNCI}.txt", "urlList": daftar}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=isi, headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        print(host, len(daftar), "alamat, status", r.status)


if __name__ == "__main__":
    semua = os.environ.get("GITHUB_EVENT_NAME") == "push"
    for host in (BLOG, UTAMA):
        try:
            kirim(host, sitemap(host) if semua else (baru_tayang() if host == BLOG else []))
        except Exception as e:
            print(host, "gagal:", e)
