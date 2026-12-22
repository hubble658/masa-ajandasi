# Masa Ajandası

Spiralli masa takvimi görünümünde, tek dosyalık bir günlük ajanda. Her güne **plan** yazılır, biten işler işaretlenir ve **yapabildiklerim** listesine düşer. Telefon ve tablette uygulama gibi kullanılmak üzere tasarlandı.

**Canlı:** https://hubble658.github.io/masa-ajandasi/

| Aylık görünüm | Haftalık görünüm |
|---|---|
| <img src="ekranlar/mobil-ay.png" width="300"> | <img src="ekranlar/mobil-hafta.png" width="300"> |

| Koyu tema, gün paneli | Ayarlar |
|---|---|
| <img src="ekranlar/mobil-gun-koyu.png" width="300"> | <img src="ekranlar/mobil-ayarlar.png" width="300"> |

| Soru çözümü ve denemeler | Gün sonu raporu |
|---|---|
| <img src="ekranlar/mobil-soru.png" width="300"> | <img src="ekranlar/mobil-rapor.png" width="300"> |

<img src="ekranlar/masaustu-ay.png" alt="Tablet / masaüstü: ay yaprağı ve yanında gün paneli">

<img src="ekranlar/masaustu-yil.png" alt="Yıl görünümü, Mevsimler teması">

## Özellikler

- **Ay / Hafta / Gün / Yıl** görünümleri. Ay kutularında maddelerin başı küçük yazıyla görünür.
- Plan maddesi işaretlenince "plandan" etiketiyle Yapabildiklerim'e geçer; plansız işler de eklenebilir.
- **Kronometre:** soru çözümü, konu çalışması ve denemelere süre yazıldıysa bunların toplamı kendiliğinden kronometre olur; hiç süre yoksa günün toplamı elle (yazarak ya da oklarla) girilir. Ay ve hafta görünümünde de görünür; istenirse saat saat işaretleme kutucukları da açılır.
- **Günün sözü:** ayın başlığının altında her gün için önceden belirlenmiş kısa bir motivasyon sözü (Aralık ve Ocak için gün gün liste).
- **Soru çözümü:** bölümler (örn. Patoloji SST) ve altında konu konu yanlış / boş / doğru sayıları; her bölümün süresi ayrıca yazılır (oklarla da), toplamlar kendiliğinden hesaplanır; istenirse bölüm için net de hesaplanır.
- **Konu çalışması:** ders (önceki girişlerden öneriyle), konu ve süre; istenirse video sayısı ve video süresi (izleme hızı da hesaplanır). Rapora "Fizyo kardiyo (9 video = 8'40") 5'30" sürdü" biçiminde eklenir.
- **Denemeler:** alt alta deneme eklenir; yanlış / boş / doğru girilince net hesaplanır (4 yanlış 1 doğruyu götürür).
- **Gün sonu raporu:** kronometre, sorular, konu çalışmaları, denemeler ve günün notu mesaja hazır metin olarak toplanır; tek dokunuşla kopyala ya da paylaş. Haftanın raporları da tek seferde kopyalanabilir; hafta ve ay görünümünde toplam kronometre görünür.
- **Ertele:** yapılmayan bir işi (ya da tek dokunuşla kalan hepsini) yarına aktarma; iş bugün "yarına ertelendi" diye soluk görünür, yapıldı sayılmaz, **Geri al** ile vazgeçilir. **Yarın devam** ile bir işi bugün yapıldı sayıp yarının planına da ekleme; günün notu.
- **Ay sayfasına serbest not:** başlığın altına klavyeyle yazılan ay notu, ve **Kalem** moduyla takvimin üstüne ya da alttaki serbest alana elle yazma (bu alana klavyeyle de yazılabilir) (tablette kalemle, telefonda parmakla). Her ay kendi sayfası gibi: aya geçince yazılar o ayda kalır, dönünce geri gelir.
- **Özel günler:** resmî tatiller, Ramazan ve Kurban Bayramı, kandiller, Ramazan başlangıcı, Kadir Gecesi, Anneler Günü vb. Dinî günler tarayıcının hicri takviminden (Umm al-Qura) hesaplanır; 2026–2027 Diyanet takvimiyle karşılaştırıldı.
- **21 renk teması.** Mevsimler, Gökkuşağı gibi temalarda her ayın kendi rengi var. Açık / koyu / sisteme göre tema.
- Haftalık görünüm telefonda yan yana ya da alt alta.

## Kullanım

Kurulum yok: `index.html` dosyasını tarayıcıda açmak yeterli. Veriler tarayıcının yerel deposunda (`localStorage`) tutulur; başka cihazla eşitlenmez.

Telefonda uygulama gibi kullanmak için canlı sayfayı açıp **Ana Ekrana Ekle** deyin (Safari: Paylaş → Ana Ekrana Ekle, Chrome: ⋮ → Ana ekrana ekle).

Sayfa, claude.ai Artifact'i olarak açıldığında verileri kullanıcının hesabında tutar ve cihazlar arasında eşitler; bu ortam yoksa kendiliğinden yerel depoya geçer.

## Ekran görüntüleri

`ekranlar/` klasöründeki görüntüler örnek veriyle üretildi:

```bash
pip install playwright && playwright install chromium
python3 araclar/ekran_al.py
```

## Teknik

Tek HTML dosyası, kütüphane yok: düz JavaScript ve CSS. Yazı tipleri Google Fonts'tan (Barlow) yükleniyor. Renkler HSL tonundan türetilen CSS değişkenleriyle tanımlı; tema değişince yalnızca ton değişiyor.
