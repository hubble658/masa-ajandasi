"""README ekran görüntülerini örnek veriyle üretir: python3 araclar/ekran_al.py"""
import json, pathlib
from playwright.sync_api import sync_playwright

KOK = pathlib.Path(__file__).resolve().parent.parent
URL = (KOK / "index.html").as_uri()
OUT = KOK / "ekranlar"

def gun(plan=(), did=(), note="", **ek):
    p = [{"id": f"p{i}", "text": t, "done": d} for i, (t, d) in enumerate(plan)]
    dd = [{"id": f"x{p_['id']}", "text": p_["text"], "from": p_["id"]} for p_ in p if p_["done"]]
    dd += [{"id": f"d{i}", "text": t} for i, t in enumerate(did)]
    return {"plan": p, "did": dd, "note": note, **ek}

SORU = [
    {"id": "s1", "ad": "Patoloji SST", "sure": 360, "satir": [
        {"id": "r1", "konu": "Endokrin", "y": 14, "b": 23, "d": 32},
        {"id": "r2", "konu": "Deri", "y": 12, "b": 21, "d": 28},
        {"id": "r3", "konu": "Kas iskelet", "y": 7, "b": 14, "d": 33}]},
    {"id": "s2", "ad": "Fizyoloji tekrar", "sure": 200, "satir": [{"id": "r4", "y": 22, "b": 17, "d": 20}]},
]
DENEME = [
    {"id": "t1", "ad": "Genel deneme 3", "sure": 150, "y": 20, "b": 10, "d": 90},
    {"id": "t2", "ad": "Branş denemesi", "sure": 45, "y": 6, "b": 4, "d": 30},
]

ORNEK = {
    "2026-11-02": gun([("Haftalık plan", True), ("Spor", True)]),
    "2026-11-04": gun([("Rapor taslağı", True), ("Market", False)]),
    "2026-11-06": gun([("Proje toplantısı", True)], ["Kitap 30 sayfa"]),
    "2026-11-09": gun([("Ders çalış", True), ("Ödev 3", True), ("Spor", False)]),
    "2026-11-12": gun([("Sunum hazırla", True)]),
    "2026-11-16": gun([("Kod incelemesi", True), ("Fatura öde", True)]),
    "2026-11-18": gun([("Doktor randevusu", True)], ["Odayı topla"]),
    "2026-11-20": gun([("Makale oku", False), ("Spor", True)]),
    "2026-11-23": gun([("Haftalık plan", True), ("Ders çalış", True)]),
    "2026-11-24": gun([("Öğretmene mesaj", True)]),
    "2026-11-25": gun([("Rapor teslimi", True), ("Market", True), ("Spor", False)]),
    "2026-11-26": gun([("Kod yaz", True)], ["Yemek yaptım"]),
    "2026-11-27": gun([("Sınav tekrarı", True), ("Kitap", False)]),
    "2026-11-28": gun([("Yürüyüş", True)], ["Film izledim"]),
    "2026-11-29": gun([("Haftalık plan", True), ("Ders çalış", True), ("Çamaşır", False), ("Kitap 20 sayfa", False)],
                      ["Annemi aradım"], "Sakin bir pazar. Yarın erken başla.",
                      krono=560, soru=SORU, deneme=DENEME,
                      calisma=[{"id": "c1", "ders": "Biyokimya", "ad": "karbonhidrat bitti, 31. sayfadayım", "sure": 125},
                               {"id": "c2", "ders": "Fizyo", "ad": "kardiyo + gis", "vn": 9, "vs": 520, "sure": 330}]),
    "2026-11-30": gun([("Proje teslimi", False), ("Spor", False)]),
    "2026-12-01": gun([("Yeni ay planı", False)]),
}

for _g, _k in {"2026-11-23": 330, "2026-11-25": 420, "2026-11-26": 385, "2026-11-27": 510, "2026-11-28": 300}.items():
    ORNEK[_g]["krono"] = _k

def ac(br, w, h, mobil, ayar):
    ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2,
                         is_mobile=mobil, has_touch=mobil, locale="tr-TR")
    st = {"masa-ajandasi-v1": json.dumps(ORNEK, ensure_ascii=False), **ayar}
    ctx.add_init_script("(()=>{const s=%s;for(const k in s)localStorage.setItem(k,s[k]);})()" % json.dumps(st))
    ctx.add_init_script("(()=>{const T=new Date(2026,10,29,10).getTime();const D=Date;"
                        "class F extends D{constructor(...a){a.length?super(...a):super(T)}static now(){return T}}window.Date=F})()")
    pg = ctx.new_page(); pg.goto(URL); pg.wait_for_timeout(900)
    return ctx, pg

with sync_playwright() as p:
    br = p.chromium.launch(executable_path=str(pathlib.Path.home()/".cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell"))
    temel = {"masa-ajandasi-tema": "lacivert", "masa-ajandasi-isik": "acik", "masa-ajandasi-hafta": "yatay"}

    c, pg = ac(br, 1280, 860, False, {**temel, "masa-ajandasi-gorunum": "month"})
    pg.screenshot(path=OUT / "masaustu-ay.png"); c.close()

    c, pg = ac(br, 1280, 860, False, {**temel, "masa-ajandasi-gorunum": "year", "masa-ajandasi-tema": "mevsim"})
    pg.screenshot(path=OUT / "masaustu-yil.png"); c.close()

    c, pg = ac(br, 390, 844, True, {**temel, "masa-ajandasi-gorunum": "month"})
    pg.screenshot(path=OUT / "mobil-ay.png"); c.close()

    c, pg = ac(br, 390, 844, True, {**temel, "masa-ajandasi-gorunum": "week", "masa-ajandasi-tema": "petrol"})
    pg.screenshot(path=OUT / "mobil-hafta.png"); c.close()

    c, pg = ac(br, 390, 844, True, {**temel, "masa-ajandasi-gorunum": "month", "masa-ajandasi-isik": "koyu", "masa-ajandasi-tema": "gunbatimi"})
    pg.evaluate("document.querySelector('.panel').scrollIntoView()"); pg.wait_for_timeout(200)
    pg.screenshot(path=OUT / "mobil-gun-koyu.png"); c.close()

    c, pg = ac(br, 390, 844, True, {**temel, "masa-ajandasi-gorunum": "month"})
    pg.evaluate("window.scrollTo(0, document.querySelector('#krS').getBoundingClientRect().top + scrollY - 90)"); pg.wait_for_timeout(200)
    pg.screenshot(path=OUT / "mobil-soru.png")
    pg.evaluate("window.scrollTo(0, document.querySelector('#rapor').getBoundingClientRect().bottom + scrollY - 800)"); pg.wait_for_timeout(200)
    pg.screenshot(path=OUT / "mobil-rapor.png"); c.close()

    c, pg = ac(br, 390, 844, True, {**temel, "masa-ajandasi-gorunum": "month"})
    pg.click("#themeBtn"); pg.wait_for_timeout(300)
    pg.screenshot(path=OUT / "mobil-ayarlar.png"); c.close()
    br.close()
print("tamam")
