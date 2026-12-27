# Takvim ve Araçlar

Batman için namaz vakitli günlük takvim, şifrenizle her cihazda açılan gün notları ve on hesaplama aracı. Kurulum ve üyelik gerekmez, tarayıcıda açılır.

**Siteyi açın: [halilbayhann.github.io/Takvim-araclar](https://halilbayhann.github.io/Takvim-araclar/)**

![Sitenin bilgisayardaki görünümü: solda takvim yaprağı ve namaz vakitleri, ortada aylık takvim ve örnek notlar, sağda araçlar](gorsel/onizleme.png)

## Neler var?

**Takvim**
- Seçilen günün yaprağı: miladi ve hicri tarih, hafta numarası, altı namaz vakti
- Sıradaki vakte kalan süre
- Resmî tatiller ve dini bayramlar (yarım gün olan arefeler ayrı gösterilir)

**Notlar**
- İstediğiniz güne not yazma, düzenleme, silme ve silineni geri alma
- Aynı şifreyle girilen her bilgisayarda ve telefonda aynı notlar
- Saat verilen notlar için sesli uyarı

**Araçlar**

| Araç | Ne yapar? | Doğrudan bağlantı |
|---|---|---|
| Hesap | Parantezli dört işlem | [#hesap](https://halilbayhann.github.io/Takvim-araclar/#hesap) |
| Yüzde | Yüzde alma, oran, zam, indirim | [#yuzde](https://halilbayhann.github.io/Takvim-araclar/#yuzde) |
| KDV | KDV ekleme ve ayırma | [#kdv](https://halilbayhann.github.io/Takvim-araclar/#kdv) |
| BKİ | Beden kitle indeksi | [#bki](https://halilbayhann.github.io/Takvim-araclar/#bki) |
| Birim | Uzunluk, ağırlık, sıcaklık çevirme | [#birim](https://halilbayhann.github.io/Takvim-araclar/#birim) |
| Tarih | İki tarih arasındaki süre | [#tarih](https://halilbayhann.github.io/Takvim-araclar/#tarih) |
| Hedef | Bir tarihe kalan ya da geçen süre | [#hedef](https://halilbayhann.github.io/Takvim-araclar/#hedef) |
| Kronometre | Tur kaydeden kronometre | [#kronometre](https://halilbayhann.github.io/Takvim-araclar/#kronometre) |
| Geri sayım | Süre dolunca sesli uyarı | [#sayac](https://halilbayhann.github.io/Takvim-araclar/#sayac) |
| Yol | Mesafe, hız ve süreden eksik olanı bulma | [#yol](https://halilbayhann.github.io/Takvim-araclar/#yol) |

Telefonda tarayıcının "Ana ekrana ekle" seçeneğiyle uygulama gibi açılabilir.

## Notları kullanmak

1. Takvimin altında **İlk kez kullanıyorum**'a basıp en az 10 karakterli bir şifre belirleyin.
2. Notlarınızı yazın. Birkaç saniye içinde kaydedilirler.
3. Başka bir tarayıcıda ya da telefonda siteyi açın, aynı şifreyi yazıp **Notları aç**'a basın.

Kendi cihazınızda her seferinde şifre yazmamak için **Bu cihazda açık kalsın** seçeneğini işaretleyin. Ortak bilgisayarda işaretlemeyin; işiniz bitince **Notları kilitle**'ye basın.

**Şifrenizi unutmayın.** Şifre hiçbir yere kaydedilmediği için unutulursa notlar geri getirilemez. Üyelik ve kullanıcı adı olmadığından, şifreyi bilen herkes notları açabilir; başka yerde kullanmadığınız, tahmin edilmesi zor bir şifre seçin.

## Bilmeniz gerekenler

- Notlar tarayıcınızda şifrelenir, buluta okunamaz hâlde gönderilir (AES-256-GCM; anahtar şifrenizden PBKDF2 ile türetilir). Şifreniz sunucuya gönderilmez.
- Notları açmak ve kaydetmek için internet gerekir.
- Kayıtlı hedefler ve tema seçimi yalnız kullandığınız tarayıcıda kalır.
- Uyarıların çalması için sayfanın açık olması ve notların kilitli olmaması gerekir.

## Verilerin kaynağı

Namaz vakitleri ve hicri tarihler [Diyanet İşleri Başkanlığının Batman takviminden](https://namazvakitleri.diyanet.gov.tr/tr-TR/9288/batman-icin-namaz-vakti) alınmıştır ve 2026 ile 2027 yıllarını kapsar. Başka bir yıla bakıldığında en yakın yılın tablosu kullanılır ve sayfada belirtilir.

## Bakım

Sayfanın tamamı `index.html` dosyasındadır; derleme gerekmez.

**Yeni yıl eklemek:** Dosyadaki `VERİLER` bölümünde `VAKITLER`, `BAYRAMLAR` ve `HICRI` listelerine yeni yılı ekleyin.

**Not sunucusu:** Notlar Supabase'de `ed_esitle` tablosunda durur. Adresi `BULUT` ayarındadır; oradaki anahtar gizli değildir ve tek başına hiçbir nota erişim vermez.

**Denemek:** Windows'ta Python ve Microsoft Edge yeterlidir.

```
python test/test.py
```

Testler sahte bir sunucu kullanır, gerçek notlara dokunmaz.

## Yazı tipi

[Sofia Sans](https://github.com/lettersoup/Sofia-Sans), SIL Open Font License 1.1 ([fonts/OFL.txt](fonts/OFL.txt)).
