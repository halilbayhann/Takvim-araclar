# Takvim ve Araçlar

Batman için namaz vakitli günlük takvim, gün notları ve on hesaplama aracı. Kurulum gerekmez, tarayıcıda açılır.

**Siteyi açın: [halilbayhann.github.io/Takvim-araclar](https://halilbayhann.github.io/Takvim-araclar/)**

![Sitenin bilgisayardaki görünümü: solda takvim yaprağı ve namaz vakitleri, ortada aylık takvim, sağda araçlar](gorsel/onizleme.png)

## Neler var?

**Takvim**
- Seçilen günün yaprağı: miladi ve hicri tarih, hafta numarası, altı namaz vakti
- Sıradaki vakte kalan süre
- Resmî tatiller ve dini bayramlar (yarım gün olan arefeler ayrı gösterilir)
- Güne not ekleme; saat verilen notlar için sesli uyarı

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

## Bilmeniz gerekenler

- Notlar ve hedefler yalnız kullandığınız tarayıcıda saklanır, hiçbir yere gönderilmez. Tarayıcı verilerini temizlerseniz silinirler.
- Uyarıların çalması için sayfanın açık olması gerekir.
- Not parolası yanlışlıkla değiştirmeyi önler. Kaynak kodu herkese açık olduğu için gerçek bir güvenlik önlemi değildir.

## Verilerin kaynağı

Namaz vakitleri ve hicri tarihler [Diyanet İşleri Başkanlığının Batman takviminden](https://namazvakitleri.diyanet.gov.tr/tr-TR/9288/batman-icin-namaz-vakti) alınmıştır ve 2026 ile 2027 yıllarını kapsar. Başka bir yıla bakıldığında en yakın yılın tablosu kullanılır ve sayfada belirtilir.

## Bakım

Sayfanın tamamı `index.html` dosyasındadır; derleme gerekmez.

**Yeni yıl eklemek:** Dosyadaki `VERİLER` bölümünde `VAKITLER`, `BAYRAMLAR` ve `HICRI` listelerine yeni yılı ekleyin.

**Not parolasını değiştirmek:** Siteyi açıp F12 ile konsola aşağıdaki satırı yazın, çıkan özeti `PAROLA_OZETI` değerinin yerine koyun.

```js
await ozet("takvim-not:" + "yeni parola")
```

**Denemek:** Windows'ta Python ve Microsoft Edge yeterlidir.

```
python test/test.py
```

## Yazı tipi

[Sofia Sans](https://github.com/lettersoup/Sofia-Sans), SIL Open Font License 1.1 ([fonts/OFL.txt](fonts/OFL.txt)).
