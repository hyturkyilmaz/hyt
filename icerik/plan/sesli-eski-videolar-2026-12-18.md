# Sesli eski videolar · 18-27 Aralık 2026

Kullanıcı onayı (17 Aralık): paylaşılmamış 10 eski video, Hasan Yasin'in kendi sesiyle ve değer odaklı yapıyla yayınlanır.
Yapı: kime / ne kazanır → adımlar (slayttaki 01-02-03 ile aynı) → sonuç → liste → görüşme daveti.
Akış: kullanıcı metni okur (satır arası 1 sn), kaydı gönderir → `ses-zamanla.py` + elle kontrol → `build-reels.py --ses --zamanlama --altyazisiz` → `medya/reels-kendi-sesi.mp4`.
Saat kuralı: hafta içi ve pazar 20:50, perşembe 08:50, cuma-cumartesi 21:20 TRT.

| # | Yayın | Anahtar | Klasör | Durum |
|---|---|---|---|---|
| 1 | 18 Aralık Cuma 21:20 | PROMPT | `2026-10-20-urun-aciklama-prompt` | Seslendirme bekleniyor |
| 2 | 19 Aralık Cumartesi 21:20 | METIN | `2026-11-04-reklam-metni-prompt` | Seslendirme bekleniyor |
| 3 | 20 Aralık Pazar 20:50 | RAPOR | `2026-11-06-ga4-rapor` | Seslendirme bekleniyor |
| 4 | 21 Aralık Pazartesi 20:50 | GEO | `2026-11-07-geo-gorunurluk` | Seslendirme bekleniyor |
| 5 | 22 Aralık Salı 20:50 | TERK | `2026-11-10-sepet-terk` | Seslendirme bekleniyor |
| 6 | 23 Aralık Çarşamba 20:50 | VITRIN | `2026-11-03-chatgpt-vitrin` | Seslendirme bekleniyor |
| 7 | 24 Aralık Perşembe 08:50 | KAYDIR | `2026-11-05-carousel-reels` | Seslendirme bekleniyor |
| 8 | 25 Aralık Cuma 21:20 | INDEKS | `2026-10-17-google-indeks` | Seslendirme bekleniyor |
| 9 | 26 Aralık Cumartesi 21:20 | TOPLULUK | `2026-11-08-whatsapp-topluluk` | Seslendirme bekleniyor |
| 10 | 27 Aralık Pazar 20:50 | DESTEK | `2026-11-25-ai-destek` | Seslendirme bekleniyor |

## PROMPT · 18 Aralık Cuma 21:20

Okunacak (satır arası 1 sn):

```
1. Ürün açıklamalarını tedarikçiden kopyalıyorsan, Google da müşteri de seni diğer yüz siteden ayıramıyor. Kendi açıklamanı üç dakikada yazdırmayı iki adımda göstereyim.
2. Aynı ürün, iki açıklama. Biri "kaliteli ve şık" diyor, diğeri kumaşı, ölçüyü ve kullanımı anlatıyor. Satan ikincisi.
3. Birinci adım: prompt'un iskeletini kur. Rol, ürün, kitle, kural ve çıktı. Köşeli parantezleri kendi ürününle doldur.
4. Sonuç tablo hâlinde gelir. Model eksik bilgiyi uydurmaz, işaretler; sen tamamlarsın.
5. Yüz ürünün varsa akış aynı: ürün tablosu, prompt, kontrol ve yayın.
6. İkinci adım: yayından önce dört şeye bak. Uydurma bilgi, anahtar kelime, ölçü ve marka diline uygunluk.
7. Prompt setini istiyorsan yorumlara PROMPT yaz, DM'den göndereyim. Mağazanın tüm ürünleri için birlikte kurmak istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
Ürün açıklamlarını tedarikçiden kopyalıyorsan, Google da müşteri de seni aynı metni kullanan yüzlerce siteden ayıramıyor. Kendi açıklamanı Claude'a üç dakikada yazdırabilirsin.

Videoda iki adımda gösteriyorum:

1. Prompt'un iskeletini kur: rol, ürün, kitle, kural ve çıktı. Köşeli parantezleri kendi ürününle doldur. Model eksik bilgiyi uydurmaz, işaretler.
2. Yayından önce dört şeye bak: uydurma bilgi, anahtar kelime, ölçü ve marka diline uygunluk.

Yüz ürünün varsa akış aynı: ürün tablosu, prompt, kontrol, yayın. Sonuç: "kaliteli ve şık" yerine kumaşı, ölçüyü ve bakımı anlatan, hem Google'ın hem müşterinin okuduğu metinler.

Yorumlara PROMPT yaz, ürün açıklaması prompt setini DM'den göndereyim.

Mağazanın tüm ürünleri için birlikte kurmak istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#eticaret #yapayzeka #claude #urunaciklamasi
```

## METIN · 19 Aralık Cumartesi 21:20

Okunacak (satır arası 1 sn):

```
1. Yapay zekâdan aldığın reklam metni zayıfsa sorun çoğu zaman modelde değil, verdiğin brief'te. On metni beş satırla nasıl alacağını üç adımda göstereyim.
2. Birinci adım: beş satırlık brief yaz. Ürün, fayda, kanıt, yasak ifadeler ve format. Model verdiğin bilginin dışına çıkmasın.
3. İkinci adım: aynı ürünü beş açıdan yazdır. Fayda, kanıt, sorun, kullanım ve karşılaştırma. Her açı farklı bir kitleye konuşur.
4. Sonra metinleri risk için tara. "Asla buruşmaz" diyen ya da rakip adı geçen metin yayına çıkmaz.
5. Meta ve Google'da küçük bir test aç, kazanan metni veriye bakarak sen seç.
6. Üçüncü adım: riskli ifadeyi kanıtla değiştir. "En ucuz" yerine fiyatı, "son iki saat" yerine gerçek bitiş saatini yaz.
7. Brief şablonunu istiyorsan yorumlara METIN yaz, DM'den göndereyim. Reklam metinlerini birlikte kurmak istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
AI'dan aldığın reklam metni zayıfsa sorun çoğu zaman modelde değil, brief'te. Model bilmediği yerde tahmin eder, tahmin ettiği yerde abartır: en ucuz, asla buruşmaz, son 2 saat.

Videoda üç adımda gösteriyorum:

1. Beş satırlık brief yaz: ürün, fayda, kanıt, yasak ifadeler ve format. Format satırına Meta'da görünen ilk 125 karakteri, Google'da 30 karakterlik başlığı ve 90 karakterlik açıklamayı ekle.
2. Aynı ürünü beş açıdan yazdır: fayda, kanıt, sorun, kullanım ve karşılaştırma. Sonra varyasyonlrı yasak listesine göre tara.
3. Riskli ifadeyi kanıtla değiştir: "en ucuz" yerine fiyatı, "son 2 saat" yerine gerçek bitiş saatini yaz.

Sonuç: Meta ve Google'da test edebileceğin, mevzuata takılmayan on metin. Kazananı veriye bakarak sen seçersin.

Yorumlara METIN yaz, beş satırlık brief şablonunu ve prompt'u DM'den göndereyim.

Reklam metinlerini birlikte kurmak istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#reklam #metaads #googleads #yapayzeka
```

## RAPOR · 20 Aralık Pazar 20:50

Okunacak (satır arası 1 sn):

```
1. GA4 raporun kırk sayfa ve kimse okumuyorsa, haftada bir sayfalık bir özete geçebilirsin. Üç adımda göstereyim.
2. Birinci adım: prompt'un iskeletini kur. Veri, odak, neden, karar ve yasak. Modele ne bulacağını değil, neye bakacağını söyle.
3. Akış şöyle: GA4'ten toplu tabloyu dışa aktar, Claude bu hafta ile geçen haftayı karşılaştırsın, bir sayfa çıksın.
4. Örnek: mobil dönüşüm yüzde on sekiz düştü, organik yüzde on iki arttı. Her değişimin yanında iki olası neden.
5. İkinci adım: veri güvenliği. Toplu metrikler gider; e-posta, telefon ve kullanıcı kimliği asla modele gitmez.
6. Üçüncü adım: rapor değil, karar. En fazla üç karar, her birinin bir sahibi olsun.
7. Rapor prompt'unu istiyorsan yorumlara RAPOR yaz, DM'den göndereyim. Kendi hesabın için birlikte kurmak istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
GA4 raporun 40 sayfa ve kimse okumuyorsa, haftada bir sayfalık bir özete geçmenin zamanı geldi.

Videoda üç adımda gösteriyorum:

1. Prompt'un iskeletini kur: veri, odak, neden, karar ve yasak. Modele ne bulacağını değil, neye bakacağını söyle.
2. Veriyi güvenli hazırla. GA4'ten toplu tabloyu dışa aktar; e-posta, telefon ve kullanıcı kimliği asla modele gitmez.
3. Rapor değil, karar iste. Claude bu haftayı geçen haftayla karşılaştırp %10'dan büyük değişimleri ve olası nedenlerini yazsın; sonunda en fazla üç karar, her birinin bir sahibi.

Sonuç: pazartesi toplantısına 40 sayfa değil, okunan bir sayfa ve üç karar götürürsün.

Yorumlara RAPOR yaz, haftalık GA4 rapor prompt'unu ve tablo şablonunu DM'den göndereyim.

Kendi hesabın için birlikte kurmak istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#ga4 #analitik #yapayzeka #dijitalpazarlama
```

## GEO · 21 Aralık Pazartesi 20:50

Okunacak (satır arası 1 sn):

```
1. Müşterilerin artık Google'dan önce yapay zekâ asistanlarına soruyor. Seni öneriyorlar mı, ayda bir saatte ölçebilirsin. Üç adımda göstereyim.
2. Birinci adım: on soruyu dört asistana sor. ChatGPT, Gemini, Claude ve Perplexity. Her yanıtta iki şeye bak: anıldın mı, kaynak oldun mu?
3. Sonucu tabloya yaz. Örnek: kırk yanıtın dokuzunda anıldın, dördünde kaynak sendin.
4. Her ay aynı döngü: en zayıf soruyu bul, o soruya sayfa yaz, gelecek ay aynı soruları tekrar sor.
5. İkinci adım: sayfayı alıntılanacak gibi kur. Net cevap ilk iki cümlede, kanıt rakamla, güncelleme tarihi görünür.
6. Üçüncü adım: hizmet sayfanı cevaba çevir. "Biz kimiz" yerine kime, ne kadar sürede, ne çıktı verdiğini yaz.
7. Ölçüm tablosunu istiyorsan yorumlara GEO yaz, DM'den göndereyim. Markan için birlikte ölçmek istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
Müşterilerin artık Google'dan önce AI asistanlarına soruyor. Seni öneriyorlar mı, ayda bir saatte ölçebilirsin.

Videoda üç adımda gösteriyorum:

1. Müşterilerinin soracağı 10 soruyu ChatGPT, Gemini, Claude ve Perplexity'ye sor. Dört asistanlrda iki şeye bak: anıldın mı, kaynak oldun mu? Sonucu tabloya yaz.
2. Sayfanı alıntılanacak gibi kur: net cevap ilk iki cümlede, kanıt rakamla, güncelleme tarihi görünür.
3. Hizmet sayfanı cevaba çevir. "Biz kimiz" yerine kime, ne kadar sürede, ne çıktı verdiğini yaz.

Sonuç: her ay hangi soruda görünmediğini bilir, o soruya cevap veren sayfayı yazarsın. Garanti yok ama alıntılanma olasılığın artar.

Yorumlara GEO yaz, 10 soru ve 4 asistanlık ölçüm tablosunu DM'den göndereyim.

Markan için birlikte ölçmek istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#geo #seo #yapayzeka #dijitalpazarlama
```

## TERK · 22 Aralık Salı 20:50

Okunacak (satır arası 1 sn):

```
1. Sepetini bırakan müşteriye dönmek satış getirir. Onay almadan dönmek ise risk. İzinli sepet hatırlatmasını üç adımda göstereyim.
2. Her şey bir onay kapısından geçer: ticari ileti onayı ve İYS kaydı varsa mesaj gider, yoksa gitmez.
3. Birinci adım: kanalı doğru seç. E-posta ve SMS'te onay gerekir ve her mesajda ret bağlantısı olur.
4. İkinci adım: üç mesaj yeter. Bir saat, yirmi dört saat ve yetmiş iki saat. Sonra dur.
5. Üçüncü adım: büyük liste değil, onaylı liste. Onay tarihini sakla.
6. Göndermeden önce kontrol et: sahte aciliyet ya da olmayan indirim varsa düzelt. Bu not hukuki görüş değildir.
7. E-posta şablonlarını istiyorsan yorumlara TERK yaz, DM'den göndereyim. Mağazan için akışı birlikte kurmak istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
Sepetini bırakan müşteriye dönmek satış getirir. Onay almadan dönmek ise hem müşteriyi yorar hem yasal risk taşır.

Videoda üç adımda gösteriyorum:

1. Kanalı doğru seç. E-posta ve SMS ile hatırlatma için ticari ileti onayı ve İYS kaydı gerekir; her mesajda ret bağlantısı olur.
2. Üç mesaj yeter: 1 saat sonra nazik hatırlatma, 24 saat sonra soru ve yardım teklifi, 72 saat sonra son mesaj. Sonra dur.
3. Büyük liste değil, onaylı liste. Onay tarihini sakla; onayı olmayana mesaj gitmez.

Göndermeden önce kontrol et: sahte aciliyet ya da olmayan indirim varsa düzelt. Hatırlatmlar ısrara dönünce müşteri ret bağlantısına basar.

Sonuç: izinli, ölçülü ve satış getiren bir sepet akışı. Bu not hukuki görüş değildir.

Yorumlara TERK yaz, izinli sepet terk akışını ve 3 e-posta şablonunu DM'den göndereyim.

Mağazan için birlikte kurmak istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#eticaret #emailpazarlama #kvkk #dijitalpazarlama
```

## VITRIN · 23 Aralık Çarşamba 20:50

Okunacak (satır arası 1 sn):

```
1. Müşterin artık ürün ararken ChatGPT'ye soruyor. Asistan kıyaslıyor, satış ise senin sitende bitiyor. Ürününün o listeye girmesini üç adımda göstereyim.
2. Yolculuk şöyle: müşteri soruyor, asistan ürünleri kıyaslıyor, karar verince senin sitene geliyor ve ödeme orada yapılıyor.
3. Birinci adım: asistanın neyi okuduğunu bil. Başlık, fiyat, özellikler ve yorumlar. Belirsiz bilgi kıyas tablosunda elenir.
4. İkinci adım: ürün kartını kıyaslanabilir yaz. "Doğal kumaş" değil, "yüzde yüz keten". Beden tablosu ekli.
5. Üçüncü adım: yapay zekâdan gelen trafiği GA4'te ayrı bir kanalda ölç. Organik içinde kaybolmasın.
6. Ayda bir kendi ürününü asistana sor ve sonucu kaydet.
7. Ürün kartı şablonunu istiyorsan yorumlara VITRIN yaz, DM'den göndereyim. Kataloğunu birlikte hazırlamak istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
Müşterin artık ürün ararken ChatGPT'ye soruyor. Asistan kıyaslıyor, karar verince müşteri senin sitene geliyor ve satış orada bitiyor. Ürünün o kıyas listesine giriyor mu?

Videoda üç adımda gösteriyorum:

1. Asistanın neyi okuduğunu bil: başlık, fiyat, özellikler ve yorumlar. Belirsiz bilgi kıyas tablosunda elenir.
2. Ürün kartını kıyaslanbilir yaz. "Doğal kumaş" değil "%100 keten", "standart beden" değil beden tablosu.
3. AI trafiğini GA4'te ayrı bir kanal grubunda ölç ki organik içinde kaybolmasın.

Sonuç: asistanın okuyup kıyaslayabildiği ürün kartları ve bu kanaldan gelen satışı gösteren temiz bir rapor. Ayda bir kendi ürününü sor, sonucu kaydet.

Yorumlara VITRIN yaz, AI alışverişe hazır ürün kartı şablonunu DM'den göndereyim.

Kataloğunu birlikte hazırlamak istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#eticaret #chatgpt #seo #urunkarti
```

## KAYDIR · 24 Aralık Perşembe 08:50

Okunacak (satır arası 1 sn):

```
1. Instagram'da hangi formata emek vereceğini düşünüyorsan, carousel'e bir daha bak. Takipçi etkileşiminde öne geçti. Doğru kurmayı üç adımda göstereyim.
2. Socialinsider'ın verisine göre takipçi başına etkileşimde carousel, Reels'in biraz önünde; tek görsel ise çok geride.
3. Müzik eklenen carousel bazı hesaplarda Reels akışında da görünebiliyor. Bir içerik, iki şans.
4. Birinci adım: kapak tek iş yapar, durdurur. En fazla sekiz kelime ve bir rakam.
5. İkinci adım: başkasının listesini değil, kendi örneğini ve ekran görüntünü kullan.
6. Üçüncü adım: paylaşmadan önce beş kontrol. Kapak, akış, okunurluk, müzik ve çağrı.
7. Kontrol listesini istiyorsan yorumlara KAYDIR yaz, DM'den göndereyim. Hesabının içerik düzenini birlikte kurmak istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
Instagram'da hangi formata emek vereceğini düşünüyorsan carousel'e bir daha bak. Socialinsider'ın 2026 ikinci çeyrek verisinde takipçi başına etkileşim carousel'de %0,50, Reels'te %0,48, tek görselde %0,33.

Videoda üç adımda gösteriyorum:

1. Kapak tek iş yapar: durdurur. En fazla 8 kelime ve 1 rakam.
2. Başkasının listesini değil, kendi örneğini ve ekran görüntünü kullan. Instagram özgün içeriği öne çıkardığını açıkladı.
3. Paylaşmadan önce 5 kontrol: kapak, akış, okunurluk, müzik ve çağrı.

Sonuç: kaydedilen ve paylaşılan carousel'ler. Erişimde Reels hâlâ önde, ama etkileşmi belirleyen asıl şey format değil, kapak.

Yorumlara KAYDIR yaz, carousel kontrol listesini ve kapak şablonunu DM'den göndereyim.

Hesabının içerik düzenini birlikte kurmak istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#instagram #sosyalmedya #icerikpazarlamasi #dijitalpazarlama
```

## INDEKS · 25 Aralık Cuma 21:20

Okunacak (satır arası 1 sn):

```
1. Sayfanı yayınladın ve Google'da çıkmıyor mu? Ne kadar beklemen gerektiğini Google'ın kendisi söyledi. İki adımda göstereyim.
2. Google'ın verdiği tipik süreler: yeni sayfa yaklaşık yirmi saatte bulunuyor, bilinen sayfa otuz günde yeniden taranıyor, çekirdek güncelleme sonrası toparlanma üç ila altı ay.
3. Kontrolü Search Console verisi ve Claude ile yap: gösterim almayan sayfaları listele, dizin durumuna bak.
4. Karar basit: iki gün geçtiyse ve sayfa bulunmadıysa bak; iki saat geçtiyse bekle.
5. Birinci adım: bu kontrol prompt'unu kaydet ve her pazartesi çalıştır.
6. İkinci adım: beklentini değişikliğin türüne göre ayarla. Gereksiz değişiklik, beklemekten daha pahalıya patlar.
7. Prompt setini istiyorsan yorumlara INDEKS yaz, DM'den göndereyim. Siten için birlikte bakmak istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
Sayfanı yayınladın ve Google'da hâlâ çıkmıyor mu? Ne kadar beklemen gerektiğini bu sefer Google'ın kendisi söyledi.

2 Ekim'de Search Central Live'da Gary Illyes tipik süreleri paylaştı: yeni bir sayfa yaklaşık 20 saatte bulunuyor, bilinen bir sayfa ortalama 30 günde yeniden taranıyor, çekirdek güncelleme sonrası toparlanma 3 ile 6 ay sürüyor.

Videoda iki adımda gösteriyorum:

1. Haftalık kontrol prompt'unu kaydet: Search Console verisinden son 28 günde hiç gösterim almayan sayfalrın listesini çıkar, her biri için dizin durumu ve tek cümlelik öneri.
2. Beklentini değişikliğin türüne göre ayarla. İki gün geçtiyse ve sayfa bulunmadıysa bak; iki saat geçtiyse bekle.

Sonuç: panik yerine ölçü. Gereksiz değişiklik, beklemekten daha pahalıya patlar.

Yorumlara INDEKS yaz, haftalık dizin kontrolü prompt setini DM'den göndereyim.

Siten için birlikte bakmak istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#seo #googlesearchconsole #yapayzeka #dijitalpazarlama
```

## TOPLULUK · 26 Aralık Cumartesi 21:20

Okunacak (satır arası 1 sn):

```
1. Instagram'da görünürsün, ama müşterinle asıl konuştuğun yer bir topluluk olabilir. WhatsApp Topluluğu'nu üç adımda kurmayı göstereyim.
2. Yapı: bir duyuru grubu ve dört konu grubu. E-ticaret, yapay zekâ, reklam ve SEO.
3. Birinci adım: gizlilik. Numaranın kime görüneceğini davet mesajında açıkça yaz. Duyuru grubunda üye listesi gizli, yalnız yöneticiler görünür.
4. İkinci adım: ritim. Haftada üç mesaj yeter: pazartesi gelişme, çarşamba soru, cuma şablon.
5. Üçüncü adım: duyuruyu okunur yaz. Tek başlık, üç madde, tek bağlantı.
6. Haftanın sorularını kişi bilgilerini çıkararak özetle, cevabı cuma paylaş.
7. Kurulum şablonunu istiyorsan yorumlara TOPLULUK yaz, DM'den göndereyim. Kendi topluluğunu birlikte kurmak istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
Instagram'da görünürsün ama asıl konuşmlar bir toplulukta olur. Takipçini WhatsApp Topluluğu'na taşımak, yorumdan sonra ilişkiyi sürdürmenin en sade yolu.

Videoda üç adımda gösteriyorum:

1. Gizlilik: numaranın kime görüneceğini davet mesajında açıkça yaz. Duyuru grubunda üye listesi gizli, yalnız yöneticiler görünür.
2. Ritim: haftada 3 mesaj yeter. Pazartesi gelişme, çarşamba soru, cuma şablon.
3. Duyuru: tek başlık, 3 madde, tek bağlantı. Uzun paragrafı kimse okumaz.

Sonuç: sessizce sönmeyen, gürültüyle de bunaltmayan bir topluluk. Haftanın sorularını kişi bilgilerini çıkararak özetle, cevabı cuma paylaş.

Yorumlara TOPLULUK yaz, topluluk kurulum ve haftalık ritim şablonunu DM'den göndereyim.

Kendi topluluğunu birlikte kurmak istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#whatsapp #topluluk #sosyalmedya #dijitalpazarlama
```

## DESTEK · 27 Aralık Pazar 20:50

Okunacak (satır arası 1 sn):

```
1. Yoğun dönemde destek yükü katlanıyorsa çözüm basit bir iş bölümü: yapay zekâ yanıtı yazsın, insan göndersin. Üç adımda göstereyim.
2. Akış şöyle: soru gelir, kişisel veriden ayıklanır, sınıflanır, yapay zekâ taslak yazar, insan onaylar.
3. Birinci adım: devir kuralı. Ödeme sorunu, hukuki şikâyet ve öfkeli müşteri doğrudan insana gider.
4. İkinci adım: modele kişisel veri gitmez. Ad, telefon, adres ve sipariş numarası taslaktan önce ayıklanır.
5. Üçüncü adım: yanıt robot gibi değil, insan gibi olsun. Model yalnız hazır yanıt havuzunu kullanır, söz uydurmaz.
6. Günün sonunda yapay zekânın kaç soruyu taslakladığına bak, yeni soruyu havuza ekle.
7. Kural setini istiyorsan yorumlara DESTEK yaz, DM'den göndereyim. Destek sürecini birlikte kurmak istersen DM'de "görüşme" yaz.
```

Paylaşım metni:

```
Yoğun dönemde destek yükü katlanıyorsa çözüm basit bir iş bölümü: AI yanıtı yazsın, insan göndersin. Yıl sonu siparişleri ve iadeler hızlanmadan kurmanın tam zamanı.

Videoda üç adımda gösteriyorum:

1. Devir kuralı: ödeme sorunu, hukuki şikâyet ve öfkeli müşteri doğrudan insana gider. Kargo, beden ve iade gibi tekrar eden sorularda AI taslak yazar.
2. Modele kişisel veri gitmez. Ad, telefon, adres ve sipariş numarası taslaktan önce ayıklanır.
3. Yanıt robot gibi değil, insan gibi olsun. Model yalnız hazır yanıt havuzunu kullanır; politika dışı söz vermez, tarih uydurmaz.

Sonuç: müşterilrin aldığı yanıt hem hızlı hem doğru olur, ekip yalnız gerçekten insan isteyen sorulara zaman ayırır.

Yorumlara DESTEK yaz, AI destekli müşteri hizmetleri kural setini DM'den göndereyim.

Destek sürecini birlikte kurmak istersen DM'de "görüşme" yaz; birebir danışmanlık ve eğitim seçeneklerini ileteyim.

#musterideneyimi #yapayzeka #eticaret #claude
```
