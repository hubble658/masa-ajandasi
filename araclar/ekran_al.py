"""README ekran görüntülerini örnek veriyle üretir: python3 araclar/ekran_al.py"""
import json, pathlib
from playwright.sync_api import sync_playwright

KOK = pathlib.Path(__file__).resolve().parent.parent
URL = (KOK / "index.html").as_uri()
OUT = KOK / "ekranlar"

def gun(plan=(), did=(), note=""):
    p = [{"id": f"p{i}", "text": t, "done": d} for i, (t, d) in enumerate(plan)]
    dd = [{"id": f"x{p_['id']}", "text": p_["text"], "from": p_["id"]} for p_ in p if p_["done"]]
    dd += [{"id": f"d{i}", "text": t} for i, t in enumerate(did)]
    return {"plan": p, "did": dd, "note": note}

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
                      ["Annemi aradım"], "Sakin bir pazar. Yarın erken başla."),
    "2026-11-30": gun([("Proje teslimi", False), ("Spor", False)]),
    "2026-12-01": gun([("Yeni ay planı", False)]),
}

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
    pg.click("#themeBtn"); pg.wait_for_timeout(300)
    pg.screenshot(path=OUT / "mobil-ayarlar.png"); c.close()
    br.close()
print("tamam")
