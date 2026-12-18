#!/usr/bin/env python3
"""Her kanalin her linkini derinlemesine dener: ana liste -> alt liste -> parca indirme -> 12 sn sonra
listenin ilerleyip ilerlemedigi (donma). Sonuc: kanal_rapor.txt"""
import json, re, time, sys, urllib.request, urllib.parse, ssl, concurrent.futures as cf
UA = "Mozilla/5.0 (Linux; Android 14; MiTV-AFMU1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
ctx = ssl.create_default_context()

def al(url, h, n=None, t=15):
    r = urllib.request.Request(url, headers={"User-Agent": UA, **h})
    with urllib.request.urlopen(r, timeout=t, context=ctx) as y:
        return y.status, y.geturl(), y.read(n or 1500000)

def medya(url, h):
    s, son, b = al(url, h)
    m = b.decode("utf-8", "ignore")
    if "#EXT-X-STREAM-INF" in m:
        satir = m.splitlines()
        ilk = None
        for i, x in enumerate(satir):
            if x.startswith("#EXT-X-STREAM-INF"):
                for y in satir[i+1:]:
                    if y.strip() and not y.startswith("#"):
                        ilk = urllib.parse.urljoin(son, y.strip()); break
                break
        if not ilk: return None, son, m
        s, son, b = al(ilk, h); m = b.decode("utf-8", "ignore")
    return son, son, m

def sira(m):
    r = re.search(r"#EXT-X-MEDIA-SEQUENCE:(\d+)", m); return int(r.group(1)) if r else -1

def dene(url, h):
    if ".mpd" in url:
        s, _, b = al(url, h, 4000); return "TAMAM(mpd)" if s == 200 else f"HATA {s}"
    try:
        mu, son, m = medya(url, h)
    except urllib.error.HTTPError as e: return f"HATA {e.code}"
    except Exception as e: return "ULASILAMADI " + type(e).__name__
    if mu is None: return "BOS ana liste"
    if "#EXTINF" not in m: return "BOS liste"
    parca = [x.strip() for x in m.splitlines() if x.strip() and not x.startswith("#")]
    if not parca: return "PARCA YOK"
    pu = urllib.parse.urljoin(mu, parca[-1])
    try:
        s, _, b = al(pu, h, 200000)
        if len(b) < 1000: return f"PARCA KUCUK {len(b)}B"
    except urllib.error.HTTPError as e: return f"PARCA HATA {e.code}"
    except Exception as e: return "PARCA ULASILAMADI " + type(e).__name__
    if "#EXT-X-ENDLIST" in m: return "BITMIS (canli degil)"
    q1, p1 = sira(m), parca[-1]
    time.sleep(12)
    try:
        _, _, b = al(mu, h); m2 = b.decode("utf-8", "ignore")
    except Exception: return "TAMAM? (2. okuma hatasi)"
    p2 = [x.strip() for x in m2.splitlines() if x.strip() and not x.startswith("#")]
    if sira(m2) == q1 and p2 and p2[-1] == p1: return "DONUK (liste ilerlemiyor)"
    return "TAMAM"

def kanal(k):
    h = k.get("basliklar", {})
    sonuc = []
    for u in k["urls"]:
        e1 = cf.ThreadPoolExecutor(1)
        f1 = e1.submit(dene, u, h)
        try: sonuc.append((u, f1.result(timeout=75)))
        except cf.TimeoutError: sonuc.append((u, "ZAMAN ASIMI"))
        e1.shutdown(wait=False)
    iyi = any(r.startswith("TAMAM") for _, r in sonuc)
    return k["no"], k["name"], k.get("kategori", ""), iyi, sonuc

if sys.argv[1].endswith(".txt"):
    d = []
    for i, x in enumerate(open(sys.argv[1])):
        p = x.strip().split("|")
        if len(p) >= 2:
            k = {"no": i + 1, "name": p[0].strip(), "urls": [p[1].strip()]}
            if len(p) > 2 and p[2].strip(): k["basliklar"] = {"Referer": p[2].strip(), "Origin": p[2].strip().rstrip("/")}
            d.append(k)
else:
    d = json.load(open(sys.argv[1]))["kanallar"]
with cf.ThreadPoolExecutor(24) as ex: hepsi = sorted(ex.map(kanal, d))
import os
with open("kanal_rapor.txt", "w") as f:
    bozuk = [x for x in hepsi if not x[3]]
    f.write(f"Toplam {len(hepsi)}, calisan {len(hepsi)-len(bozuk)}, bozuk {len(bozuk)}\n\n")
    for no, ad, kat, iyi, s in hepsi:
        f.write(f"{'OK ' if iyi else 'XX '} {no:3} {ad} [{kat}]\n")
        for u, r in s: f.write(f"      {r} | {u}\n")

os._exit(0)
