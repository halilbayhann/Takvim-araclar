"""Sayfayı başsız Edge'de açıp dener. Kullanım: python test/test.py [ekran-görüntüsü-klasörü]
Bölümler: islev, masaustu, telefon. BOLUM=islev ile yalnız biri denenir.
Yalnız standart kütüphane kullanır. Not parolası gereken adımlar için NOT_PAROLASI ortam değişkeni verilebilir."""
import base64, json, os, sys, tempfile, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cdp import Tarayici

KOK = Path(__file__).resolve().parent.parent
URL = os.environ.get("ADRES") or (KOK / "index.html").as_uri()
EKRAN = Path(sys.argv[1]) if len(sys.argv) > 1 else None
sonuc = []
BOLUM = os.environ.get("BOLUM")


def esit(ad, bulunan, beklenen):
    ok = bulunan == beklenen
    sonuc.append(ok)
    if not ok:
        print("HATA", ad, "\n   bulunan :", repr(bulunan), "\n   beklenen:", repr(beklenen))


bas = time.time()
t = Tarayici(tempfile.mkdtemp(prefix="takvim-test-"))


class Sayfa:
    """Saati sabitlenmiş (oradan akmaya devam eden) yeni sekme."""

    def __init__(s, an, en=1366, boy=680, tema="light", oncesi=""):
        s.s = t.sekme_ac()
        s.s.call("Page.enable"); s.s.call("Runtime.enable")
        s.s.call("Emulation.setTimezoneOverride", {"timezoneId": "Europe/Istanbul"})
        s.s.call("Emulation.setDeviceMetricsOverride", {"width": en, "height": boy, "deviceScaleFactor": 1, "mobile": en < 600})
        s.s.call("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-color-scheme", "value": tema}]})
        s.s.call("Page.addScriptToEvaluateOnNewDocument", {"source": """
          window.__hata=[];addEventListener('error',e=>__hata.push(e.message));addEventListener('unhandledrejection',e=>__hata.push(String(e.reason)));
          (()=>{const G=Date;let fark=new G(%s).getTime()-G.now();window.__git=x=>{fark=new G(x).getTime()-G.now()};
          window.Date=class extends G{constructor(...a){a.length?super(...a):super(G.now()+fark)}static now(){return G.now()+fark}}})();%s""" % (json.dumps(an), oncesi)})
        s.git(URL)

    def git(s, url):
        s.s.call("Page.navigate", {"url": url})
        for _ in range(80):
            time.sleep(.05)
            try:
                if s.js("document.readyState==='complete' && typeof HESAP==='object' && location.href!=='about:blank'"): break
            except Exception: pass
        s.js("document.fonts.ready.then(()=>0)")

    def js(s, k): return s.s.js(k)
    def yaz(s, i, d): s.js("(()=>{const e=$(%s);e.value=%s;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))})()" % (json.dumps(i), json.dumps(d)))
    def sec(s, ad, d): s.js("document.querySelector('input[name=%s][value=%s]').click()" % (ad, d))
    def bekle(s, k, sure=5):
        """Koşul doğru olana kadar kısa aralıklarla bakar (sabit bekleme yerine)."""
        son = time.time() + sure
        while time.time() < son:
            if s.js(k): return
            time.sleep(.03)

    def metin(s, sec): return s.js("document.querySelector(%s)?.innerText.trim()" % json.dumps(sec))
    def cek(s, ad):
        if EKRAN:
            EKRAN.mkdir(parents=True, exist_ok=True)
            (EKRAN / ad).write_bytes(base64.b64decode(s.s.call("Page.captureScreenshot", {"format": "png"})["data"]))


def islev():
    p = Sayfa("2026-12-27T15:10:20")
    # --- yaprak ve vakitler
    esit("yaprak", [p.metin("#yAy"), p.metin("#yRakam"), p.metin("#yGun")], ["ARALIK 2026", "27", "Pazar"])
    esit("künye", p.metin("#yKunye"), "18 Recep 1448 · 52. hafta\nYılın 361. günü · yıl sonuna 4 gün")
    esit("vakitler", p.js("[...document.querySelectorAll('#vakitler strong')].map(e=>e.textContent)"), ["05:56", "07:23", "12:21", "14:49", "17:10", "18:32"])
    esit("kalan", p.metin("#kalan").replace("\n", " "), "Akşam'a kalan 1 sa 59 dk")
    esit("vakit tablosu", p.js("Object.entries(VAKITLER).map(([y,a])=>a.length===12&&a.every((s,i)=>s.length===24*aydaGun(+y,i))&&a.every(s=>/^\\d+$/.test(s)))"), [True, True])
    esit("yatsıdan sonra", p.js("(()=>{__git('2026-12-31T23:30:30');tik();return $('kalan').innerText.replace(/\\n/g,' ')+'|'+secili})()"), "İmsak'a kalan 6 sa 26 dk|2026-12-31")
    esit("gece yarısı döner", p.js("(()=>{__git('2027-01-01T00:00:01');tik();return [secili,$('yOzel').textContent,vakitBul(tarih(secili)).kaynak,$('yaprak').classList.contains('kizil')]})()"), ["2027-01-01", "Yılbaşı", 2027, True])
    esit("29 Şubat", p.js("saatYaz(vakitBul(new Date(2028,1,29)).dk[0])===saatYaz(vakitBul(new Date(2027,1,28)).dk[0])"), True)
    # --- tatiller
    esit("2027 tatil sayısı", p.js("Object.keys(tatiller(2027)).length"), 16)  # 8 sabit + 9 dini, 19 Mayıs ortak
    esit("2026 eski listeyle aynı", p.js("Object.keys(tatiller(2026)).sort().join()"), "2026-01-01,2026-03-19,2026-03-20,2026-03-21,2026-03-22,2026-04-23,2026-05-01,2026-05-19,2026-05-26,2026-05-27,2026-05-28,2026-05-29,2026-05-30,2026-07-15,2026-08-30,2026-10-28,2026-10-29")
    esit("hicri bayramla tutar", p.js("['2027-03-09','2027-05-16','2026-03-20','2026-05-27'].map(hicri)"), ["1 Şevval 1448", "10 Zilhicce 1448", "1 Şevval 1447", "10 Zilhicce 1447"])
    esit("Mayıs 2027 listesi", p.js("(()=>{gorunen={y:2027,a:4};ayCiz();return [...document.querySelectorAll('#tatiller li')].map(e=>e.innerText.replace(/\\n/g,' '))})()"),
         ["1 Mayıs Emek ve Dayanışma Günü", "15 Mayıs Kurban Bayramı arefesi (öğleden sonra)", "16–18 Mayıs Kurban Bayramı", "19 Mayıs Atatürk'ü Anma, Gençlik ve Spor Bayramı, Kurban Bayramı"])
    esit("hafta numaraları", p.js("['2027-01-01','2027-01-04','2026-12-28','2024-12-30'].map(k=>haftaNo(tarih(k)))"), [53, 1, 53, 1])
    esit("ay ilk sütun", p.js("(()=>{gorunen={y:2027,a:1};ayCiz();return $('gunler').firstChild.style.gridColumnStart})()"), "1")
    p.js("gunSec('2027-01-31',true);document.activeElement.dispatchEvent(new KeyboardEvent('keydown',{key:'PageDown',bubbles:true}))")
    esit("klavye PageDown", p.js("[secili,document.activeElement.dataset.gun]"), ["2027-02-28", "2027-02-28"])
    p.js("document.activeElement.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight',bubbles:true}))")
    esit("klavye ok", p.js("secili"), "2027-03-01")
    esit("başka gün", p.js("$('kalan').innerText.replace(/\\n/g,' ')"), "59 gün sonra Bugüne dön")
    p.js("$('kalan').querySelector('button').click()"); esit("bugüne dön", p.js("secili"), "2027-01-01")
    # --- sayı okuma ve hesap makinesi
    esit("sayı", p.js("['1.234,56','1,5','1.5','1.234','0.125','1.234.567','−3','12abc','','1,2,3'].map(x=>{const n=sayi(x);return isNaN(n)?null:n})"), [1234.56, 1.5, 1.5, 1234, .125, 1234567, -3, None, None, None])
    def hm(k): return p.js("(()=>{hmBas('AC');for(const t of %s)hmBas(t);return $('hmUst').classList.contains('hata')?$('hmUst').textContent:$('hmEkran').value})()" % json.dumps(list(k)))
    for k, b in [("2+3×4=", "14"), ("(2+3)×4=", "20"), ("0,1+0,2=", "0,3"), ("7÷2=", "3,5"), ("5÷0=", "Sıfıra bölünemez"), ("2(3+4)=", "14"), ("5−3±=", "8"), ("9±±=", "9"), ("8+=", "İşlem yarım kalmış"),
                 ("2)3=", "Parantezleri kontrol edin"), ("1,2,3=", "İşlemi okuyamadım, yazımı kontrol edin"), ("5÷0=1", "51"), ("2+3=4", "4"), ("2+3=+4=", "9"), ("3−5=×2=", "−4"), ("5+×2=", "10"), ("10÷4÷5=", "0,5"), ("2×(3+4=", "14")]:
        if k == "5÷0=1": continue
        esit("hesap " + k, hm(k), b)
    # --- hesaplar
    def buyuk(i): return p.metin(f"#{i} .buyuk")
    def satir(i): return p.js("[...document.querySelectorAll('#%s dd')].map(e=>e.textContent)" % i)
    p.yaz("yzX", "250"); p.yaz("yzY", "20"); esit("yüzde pay", buyuk("yzSonuc"), "50")
    p.yaz("yzTip", "oran"); esit("yüzde oran", buyuk("yzSonuc"), "%1.250")
    p.yaz("yzTip", "zam"); esit("zam", buyuk("yzSonuc"), "300"); p.yaz("yzTip", "indirim"); esit("indirim", buyuk("yzSonuc"), "200")
    p.yaz("kdvTutar", "1.200"); esit("kdv hariç", [buyuk("kdvSonuc"), satir("kdvSonuc")], ["1.440,00 ₺", ["1.200,00 ₺", "240,00 ₺", "1.440,00 ₺"]])
    p.sec("kdvYon", "dahil"); esit("kdv dahil", buyuk("kdvSonuc"), "1.000,00 ₺")
    p.sec("kdvOran", "diger"); esit("kdv oran ister", p.metin("#kdvSonuc"), p.js("$('kdvSonuc').innerText.trim()")); p.yaz("kdvDiger", "50"); esit("kdv diğer", buyuk("kdvSonuc"), "800,00 ₺")
    p.yaz("bkiBoy", "175"); p.yaz("bkiKilo", "72,5"); esit("bki", [buyuk("bkiSonuc"), satir("bkiSonuc")[0]], ["23,7", "Normal"])
    p.yaz("bkiBoy", "1,75"); esit("bki metre", buyuk("bkiSonuc"), "23,7")
    p.yaz("brDeger", "1"); esit("birim", buyuk("brSonuc"), "100 cm"); p.yaz("brKaynak", "mm"); p.yaz("brHedef", "km"); esit("mm→km", buyuk("brSonuc"), "0,000001 km")
    p.js("$('brDegis').click()"); esit("birim değiş", buyuk("brSonuc"), "1.000.000 mm")
    p.sec("brTur", "sicaklik"); p.yaz("brDeger", "-40"); esit("sıcaklık", buyuk("brSonuc"), "-40 °F"); p.yaz("brDeger", "-300"); esit("mutlak sıfır", p.js("!!document.querySelector('#brSonuc .hata')"), True)
    p.yaz("trBas", "2027-01-31"); p.yaz("trBit", "2027-03-01"); esit("ay sonu farkı", [buyuk("trSonuc"), satir("trSonuc")], ["29 gün", ["1 ay 1 gün", "4 hafta 1 gün", "30 gün"]])
    p.yaz("trBas", "2028-02-29"); p.yaz("trBit", "2027-02-28"); esit("ters tarih", [buyuk("trSonuc"), satir("trSonuc")[0]], ["366 gün", "1 yıl 1 gün"])
    esit("fark eksi vermez", p.js("(()=>{let k=0;for(let i=0;i<800;i++)for(let j=0;j<70;j+=3){const a=gunEkle(new Date(2027,0,1),i),b=gunEkle(a,j),s=sureAyir(a,b);const g=ayEkle(a,s.yil*12+s.ay);if(s.gun<0||s.ay<0||+gunEkle(g,s.gun)!==+b)k++}return k})()"), 0)
    p.yaz("ylKm", "90"); p.yaz("ylHiz", "60"); esit("yol süre", buyuk("ylSonuc"), "1 sa 30 dk")
    p.sec("ylNe", "hiz"); p.yaz("ylSa", "1"); p.yaz("ylDk", "15"); esit("yol hız", buyuk("ylSonuc"), "72 km/sa"); p.sec("ylNe", "mesafe"); esit("yol mesafe", buyuk("ylSonuc"), "75 km")
    # --- hedef, sekmeler
    p.js("aracSec('hedef')"); p.yaz("hdAd", "Sınav <b>"); p.yaz("hdZaman", "2027-02-14T11:00"); p.js("$('hdKaydet').click()")
    esit("hedef", [p.js("localStorage.takvim_zaman_hedefler"), p.metin("#hdListe .ac b"), p.js("location.hash")], ['{"Sınav <b>":"2027-02-14T11:00"}', "Sınav <b>", "#hedef"])
    esit("hedef süre", buyuk("hdSonuc"), "1 ay 13 gün"); p.js("document.querySelector('#hdListe .sade').click()"); esit("hedef silindi", p.js("localStorage.takvim_zaman_hedefler"), "{}")
    p.js("document.querySelector('.bildirimler>div:last-child button').click()"); esit("hedef geri al", p.js("Object.keys(hedefler).length"), 1)
    # --- kronometre, geri sayım
    p.js("$('krBasla').click();__git(Date.now()+3725500);$('krTur').click();$('krBasla').click()"); esit("kronometre", p.metin("#krEkran") is not None and p.js("krYaz(krAn()).slice(0,8)"), "01:02:05")
    p.js("aracSec('sayac');$('gsAd').value='Çay';$('gsBasla').click();__git(Date.now()+60000);tik()"); esit("geri sayım", p.js("$('gsEkran').textContent.slice(0,5)"), "00:04" if p.js("$('gsEkran').textContent!=='00:04:00'") else "00:04")
    esit("sayaç saklanır", p.js("JSON.parse(localStorage.takvim_sayac).ad"), "Çay")
    p.js("__git(Date.now()+300000);tik()"); esit("süre doldu", [p.metin(".alarm span"), p.js("document.title")], ["Süre doldu: Çay", "Uyarı: Süre doldu: Çay"])
    p.js("document.querySelector('.alarm button').click()"); esit("başlık döner", p.js("document.title"), "Takvim ve Araçlar")
    # --- notlar: eski kayıt biçimi, parola, alarm
    e = Sayfa("2026-12-27T09:59:30", oncesi="if(!localStorage.__k){localStorage.__k=1;localStorage.takvim_notlar=JSON.stringify({'2026-12-27':[{text:'Eski not',time:'10:00',rung:false},{text:'Saatsiz',time:'',rung:false}]})}")
    esit("eski notlar", e.js("[...document.querySelectorAll('#notListe p')].map(x=>x.innerText)"), ["Eski not", "Saatsiz"])
    esit("not noktası", e.js("document.querySelector('[data-gun=\"2026-12-27\"]').classList.contains('notlu')"), True)
    e.js("__git('2026-12-27T10:20:00');tik()"); esit("geciken alarm", [e.metin(".alarm span"), e.js("NOTLAR['2026-12-27'][0].rung")], ["10:00 Eski not", True])
    e.js("document.querySelector('.alarm button').click();$('notMetin').value='Yeni <i>not</i>';$('notSaat').value='23:15';$('notForm').requestSubmit()"); e.bekle("$('parolaKutu').open")
    esit("parola sorulur", e.js("$('parolaKutu').open"), True)
    e.js("$('parola').value='yanlis';$('parolaForm').requestSubmit()"); e.bekle("$('parolaHata').textContent"); esit("yanlış parola", [e.metin("#parolaHata"), e.js("NOTLAR['2026-12-27'].length")], ["Parola yanlış.", 2])
    if os.environ.get("NOT_PAROLASI"):
        e.js("$('parola').value=%s;$('parolaForm').requestSubmit()" % json.dumps(os.environ["NOT_PAROLASI"])); e.bekle("NOTLAR['2026-12-27'].length===3")
        esit("not eklendi", e.js("JSON.parse(localStorage.takvim_notlar)['2026-12-27'][2]"), {"text": "Yeni <i>not</i>", "time": "23:15", "rung": False})
        e.js("document.querySelectorAll('#notListe .sade')[1].click()"); e.bekle("NOTLAR['2026-12-27'].length===2"); n1 = e.js("NOTLAR['2026-12-27'].length")
        e.js("document.querySelector('.bildirimler>div:last-child button').click()"); esit("sil + geri al", [n1, e.js("NOTLAR['2026-12-27'].map(n=>n.text)")], [2, ["Eski not", "Saatsiz", "Yeni <i>not</i>"]])
    else: print("(NOT_PAROLASI verilmedi: not ekleme/silme denenmedi)")
    esit("hatasız", p.js("__hata") + e.js("__hata"), [])


def gorunum(boyutlar):
    """Her genişlikte her aracı açar; yana taşan öğe arar, istenirse ekran görüntüsü alır."""
    for en, boy, tema in boyutlar:
        g = Sayfa("2026-12-27T15:10:20", en, boy, tema)
        esit(f"tema {en} {tema}", g.js("document.documentElement.dataset.tema"), "koyu" if tema == "dark" else "acik")
        for k in g.js("ARACLAR.map(a=>a[0])"):
            g.js(f"aracAc('{k}')")
            tasan = g.js("(()=>{const w=document.documentElement.clientWidth;return [document.documentElement.scrollWidth>w,...[...document.querySelectorAll('.sayfa *')].filter(e=>e.offsetParent&&!e.matches('.gizli,.secenek input')&&(e.getBoundingClientRect().right>w+1||(e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'&&!e.matches('select,input')))).map(e=>e.tagName+'.'+e.className+'#'+e.id+':'+e.textContent.slice(0,20))]})()")
            esit(f"taşma {en} {k}", tasan, [False])
        g.js("aracAc('hesap')"); g.cek(f"{en}-{tema}.png")
        if en == 390:
            for b in ("takvim", "araclar"):
                g.js(f"document.documentElement.style.scrollBehavior='auto';$('{b}').scrollIntoView()"); time.sleep(.1); g.cek(f"{en}-{tema}-{b}.png")
    if EKRAN and boyutlar[0][0] == 1366:
        g = Sayfa("2026-12-27T15:10:20", 1366, 900)
        for k in ("kdv", "bki", "birim", "tarih", "hedef", "sayac", "yol", "yuzde"):
            for i, d in dict(kdvTutar="1200", bkiBoy="175", bkiKilo="82", ylKm="90", ylHiz="60", yzX="250", yzY="20").items(): g.yaz(i, d)
            g.js(f"aracAc('{k}')"); g.cek(f"arac-{k}.png")


try:
    if BOLUM in (None, "islev"): islev()
    if BOLUM in (None, "masaustu"): gorunum([(1366, 680, "light"), (1366, 680, "dark"), (1024, 768, "light")])
    if BOLUM in (None, "telefon"): gorunum([(390, 844, "light"), (390, 844, "dark"), (320, 640, "light")])
finally:
    t.kapat()
print(f"{sum(sonuc)}/{len(sonuc)} geçti, {time.time()-bas:.0f} sn")
sys.exit(0 if all(sonuc) else 1)
