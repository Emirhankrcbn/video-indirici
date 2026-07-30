# Video İndirici

`yt-dlp` kütüphanesini kullanan basit bir komut satırı video indirme aracı. Verilen bir video linkini en iyi kalitede, videonun kendi başlığıyla mevcut dizine indirir.

## Özellikler

- Tek komutla video indirme
- Otomatik en iyi kalite seçimi
- Video başlığına göre otomatik dosya adlandırma
- Hata durumunda anlaşılır geri bildirim

## Gereksinimler

- Python 3.9+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)

## Kurulum

```bash
git clone https://github.com/Emirhankrcbn/video-indirici.git
cd video-indirici
pip install -r requirements.txt
```

## Kullanım

Komut satırından link vererek:

```bash
python video_indirici.py "https://www.youtube.com/watch?v=XXXXXXXX"
```

Ya da linki argüman vermeden çalıştırıp program sorduğunda yapıştırarak:

```bash
python video_indirici.py
```

## Notlar

- İndirilen dosyalar `.gitignore` ile repo dışında tutulur, diske indirilen videolar commit edilmez.
- Bu araç yalnızca kişisel/eğitim amaçlı kullanım için hazırlanmıştır. İndirdiğiniz içeriklerin telif hakkı ve kullanım şartlarına uygunluğu kullanıcının sorumluluğundadır.

## Lisans

Bu proje [MIT lisansı](LICENSE) ile lisanslanmıştır.
