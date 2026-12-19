#!/usr/bin/env python3
"""19 Aralık yayın kuyruğu için 5 platformluk Drive paketi üretir.
Kaynak: her klasördeki yayin-reels-*.md içindeki "Açıklama v2" bloğu.
Çıktı: icerik/yayin/drive-paketi-2026-12-19/<pid>/yayin_paketi.md + yayin_kuyrugu.json
"""
import re, glob, json, os, datetime as dt
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
G = os.path.join(KOK, 'icerik', 'gonderiler')
CIKTI = os.path.join(KOK, 'icerik', 'yayin', 'drive-paketi-2026-12-19')
WA = 'https://chat.whatsapp.com/GKWDdd2jVy3GNCngWVHPhh'
SITE = 'https://hyturkyilmaz.com'
SIRA = ("2026-12-04-yilbasi-hediye 2026-12-05-icerik-guncelleme 2026-12-08-ga4-bakim 2026-12-07-2027-hedef "
        "2026-12-09-ai-icerik-takvimi 2026-12-10-ajan-rutin 2026-12-06-kasim-dersleri 2026-12-01-kampanya-analiz "
        "2026-12-03-ikinci-siparis 2026-12-02-iade-yonetimi 2026-10-20-urun-aciklama-prompt 2026-11-04-reklam-metni-prompt "
        "2026-11-06-ga4-rapor 2026-11-07-geo-gorunurluk 2026-11-10-sepet-terk 2026-11-03-chatgpt-vitrin "
        "2026-11-05-carousel-reels 2026-10-17-google-indeks 2026-11-08-whatsapp-topluluk 2026-11-25-ai-destek").split()
BASLANGIC = dt.datetime(2026, 12, 21)
SAATLER = [9, 12, 15, 18, 21]
# Kullanıcı onayı 19 Aralık 19:00: kaydı hazır 3 video sırayı beklemeden hemen başlar.
ONCELIKLI = {'2026-12-08-ga4-bakim': dt.datetime(2026, 12, 19, 21), '2026-12-07-2027-hedef': dt.datetime(2026, 12, 20, 9),
             '2026-12-06-kasim-dersleri': dt.datetime(2026, 12, 20, 12)}
SIRA = [p for p in ONCELIKLI] + [p for p in SIRA if p not in ONCELIKLI]
PLATFORMLAR = ['facebook', 'instagram', 'youtube', 'linkedin', 'x']

def xlen(s):  # X: her bağlantı 23 karakter sayılır
    return len(re.sub(r'https?://\S+', 'x' * 23, s))

def ilk_cumle(p, sinir):
    cumleler = re.split(r'(?<=[.?!])\s+', p)
    out = ''
    for c in cumleler:
        if len((out + ' ' + c).strip()) <= sinir: out = (out + ' ' + c).strip()
        else: break
    return out or cumleler[0][:sinir]

def paket(pid, n):
    f = glob.glob(os.path.join(G, pid, 'yayin-reels-*.md'))[0]
    t = open(f).read()
    i = t.index('## Açıklama v2')
    hdr = t[i:t.index('```', i)]
    typo = re.search(r'Tek yazım hatası: "([^"]+)" \(doğrusu: ([^)]+)\)', hdr)
    hata, dogru = typo.group(1), typo.group(2)
    ig = re.search(r'```\n(.*?)```', t[i:], re.S).group(1).strip()
    satirlar = ig.split('\n')
    yorum = next(l for l in satirlar if l.startswith('Yorumlara '))
    m = re.match(r'Yorumlara (\S+) yaz, (.+) DM\'den göndereyim\.', yorum)
    anahtar, lead = m.group(1), m.group(2)
    lead_b = lead[0].upper() + lead[1:]
    gorusme = next(l for l in satirlar if '"görüşme"' in l)
    gm = re.match(r'(.+?) istersen DM\'de "görüşme" yaz; (.+)', gorusme)
    etiketler = satirlar[-1].split()
    govde = '\n'.join(satirlar[:-1]).strip()
    hook = satirlar[0]

    def platform(yorum_yeni, gorusme_yeni, etk):
        s = govde.replace(yorum, yorum_yeni).replace(gorusme, gorusme_yeni)
        return s + ('\n\n' + ' '.join(etk) if etk else '')

    mesaj = f'{gm.group(1)} istersen bana mesaj at; {gm.group(2)}'
    fb = platform(f'{lead_b} WhatsApp Topluluğu\'nda paylaşıyorum, bağlantı burada:\n{WA}', mesaj, etiketler)
    yt = platform(f'{lead_b} WhatsApp Topluluğu\'nda paylaşıyorum: {WA}',
                  f'{gm.group(1)} istersen {SITE} üzerinden yaz; {gm.group(2)}', etiketler + ['#shorts'])
    li = platform(f'{lead_b} WhatsApp Topluluğu\'nda paylaşıyorum, bağlantı ilk yorumda.', mesaj, etiketler[:3])
    li_yorum = f'{lead_b} WhatsApp Topluluğu\'nda paylaşıyorum: {WA}'
    yt_yorum = li_yorum
    sen = json.load(open(os.path.join(G, pid, 'senaryo.json')))
    baslik = sen['bolumler'][0]['altyazi'].replace(hata, dogru).strip()
    if len(baslik) > 100:
        baslik = ilk_cumle(hook.replace(hata, dogru), 100)
    # X
    son = f'\n\nVideoda 3 adımda. {lead_b} WhatsApp Topluluğu\'nda paylaşıyorum: {WA}\n\n' + ' '.join(etiketler[:2])
    x_hook = ilk_cumle(hook, 280 - xlen(son))
    if hata not in x_hook and dogru in x_hook:
        x_hook = x_hook.replace(dogru, hata, 1)
    x = x_hook + son
    if xlen(x) > 280:
        son = f'\n\n{lead_b} WhatsApp Topluluğu\'nda: {WA}'
        x = ilk_cumle(hook, 280 - xlen(son)) + son
    x_hata = hata in x
    if pid in ONCELIKLI:
        zaman = ONCELIKLI[pid]
    else:
        k = n - len(ONCELIKLI)
        zaman = (BASLANGIC + dt.timedelta(days=k // 5)).replace(hour=SAATLER[k % 5])
    zs = zaman.strftime('%Y-%m-%dT%H:%M:00+03:00')
    video_var = os.path.exists(os.path.join(G, pid, 'medya', 'reels-kendi-sesi.mp4'))
    return dict(pid=pid, sira=n + 1, anahtar=anahtar, lead=lead_b, hata=hata, dogru=dogru, zaman=zs, zaman_dt=zaman,
                video_var=video_var, ig=ig, fb=fb, yt=yt, yt_baslik=baslik, yt_yorum=yt_yorum, li=li, li_yorum=li_yorum,
                x=x, x_hata=x_hata)

GUNLER = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']
AYLAR = ['', 'Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']

def md(p):
    z = p['zaman_dt']
    tarih = f"{z.day} {AYLAR[z.month]} {GUNLER[z.weekday()]} {z:%H:%M} TRT"
    durum = 'Hazır (kendi sesi)' if p['video_var'] else 'Kayıt bekleniyor: video gelince bu klasöre eklenir'
    xnot = 'X\'te de aynı hata var.' if p['x_hata'] else 'X kısa metninde hata yok (hatalı kelime kısa metne girmiyor).'
    b = lambda s: '```\n' + s + '\n```'
    return f"""# Yayın paketi · {p['sira']}. sıra · {p['anahtar']} · {p['pid']}

| Alan | Değer |
|---|---|
| Video | `reels-kendi-sesi.mp4` (1080×1920, H.264, AAC, altyazısız, kendi sesi) |
| Durum | {durum} |
| Yayın | {tarih}, beş platformda aynı saat |
| Anahtar kelime | {p['anahtar']} (yalnız Instagram DM otomasyonu) |
| Lead | {p['lead']} (Drive PDF bağlantısı DM'de; diğer platformlarda WhatsApp Topluluğu) |
| Yazım hatası | "{p['hata']}" (doğrusu: {p['dogru']}). Instagram, Facebook, YouTube açıklaması ve LinkedIn'de var. {xnot} YouTube başlığı ve ilk yorumlar hatasız. |

Metinler AYNEN kullanılır. Tek kaynak: `icerik/gonderiler/{p['pid']}/yayin-reels-*.md` içindeki "Açıklama v2".

## Instagram Reels

{b(p['ig'])}

## Facebook Reels

{b(p['fb'])}

## YouTube Shorts

Başlık:

{b(p['yt_baslik'])}

Açıklama:

{b(p['yt'])}

Sabit yorum:

{b(p['yt_yorum'])}

## LinkedIn (kişisel profil)

{b(p['li'])}

İlk yorum (gönderiden hemen sonra):

{b(p['li_yorum'])}

## X

{b(p['x'])}
"""

def main():
    os.makedirs(CIKTI, exist_ok=True)
    kuyruk = dict(
        aciklama="Kendi sesli Reels kuyruğu (19 Aralık 2026 kullanıcı isteği). 20 video, 3 saat arayla 09:00, 12:00, 15:00, 18:00, 21:00 TRT, beş platformda aynı saat. Yalnız durum=hazir olan video zamanlanır. Kayıt bekleyen video slotuna yetişmezse sıra korunur: o video ve sonrakiler birer slot kayar, saatler yeniden hesaplanır. Durumlar: kayit_bekleniyor -> hazir -> planlandi -> yayinlandi | hata.",
        olusturma="2026-12-19", surum=2, degisiklik="v2 (19 Aralık 19:00): hazır 3 video öne alındı. ÖLÇÜM 19 Aralık 21:00, HEDEF 20 Aralık 09:00, DERS 20 Aralık 12:00. Kalan 17 video 21 Aralık 09:00 itibarıyla. v1 kopyası yayin_kuyrugu-v1.json.", baslangic="2026-12-19T21:00:00+03:00", slotlar=["09:00", "12:00", "15:00", "18:00", "21:00"],
        platformlar=PLATFORMLAR, videolar=[])
    for n, pid in enumerate(SIRA):
        p = paket(pid, n)
        os.makedirs(os.path.join(CIKTI, pid), exist_ok=True)
        open(os.path.join(CIKTI, pid, 'yayin_paketi.md'), 'w').write(md(p))
        d = 'hazir' if p['video_var'] else 'kayit_bekleniyor'
        kuyruk['videolar'].append(dict(
            sira=p['sira'], pid=pid, anahtar=p['anahtar'], klasor=f"Calismalar/Videolar/reels-sesli-2026-12/{pid}",
            video_tam='reels-kendi-sesi.mp4', video_platform='reels-kendi-sesi.mp4', paket='yayin_paketi.md',
            yayin_zamani=p['zaman'], durum=d,
            platformlar={k: dict(durum=d, zaman=p['zaman']) for k in PLATFORMLAR},
            metinler=dict(instagram=p['ig'], facebook=p['fb'], youtube_baslik=p['yt_baslik'], youtube=p['yt'],
                          youtube_sabit_yorum=p['yt_yorum'], linkedin=p['li'], linkedin_ilk_yorum=p['li_yorum'], x=p['x']),
            yazim_hatasi=dict(hatali=p['hata'], dogru=p['dogru'], x_te_var=p['x_hata'])))
        print(f"{p['sira']:>2} {p['anahtar']:<9} {p['zaman'][:16]} {d:<17} X={len(p['x'])} hataX={p['x_hata']} YT='{p['yt_baslik']}'")
    json.dump(kuyruk, open(os.path.join(CIKTI, 'yayin_kuyrugu.json'), 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
