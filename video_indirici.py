"""
video_indirici.py
------------------
yt-dlp kütüphanesini kullanarak verilen bir video linkini
en iyi kalitede, kendi başlığıyla mevcut dizine indirir.
"""

import sys
import yt_dlp


def video_indir(url: str) -> None:
    """Verilen video URL'sini indirir."""
    ayarlar = {
        "format": "best",
        "outtmpl": "%(title)s.%(ext)s",
    }

    print("Videonuz aranıyor, indirme işlemi birazdan başlayacak...")

    try:
        with yt_dlp.YoutubeDL(ayarlar) as ydl:
            ydl.download([url])
        print("Tebrikler! İndirme başarıyla tamamlandı.")
    except Exception as hata:
        print(f"Maalesef bir hata oluştu: {hata}")


def main() -> None:
    # Link, komut satırından argüman olarak verilebilir:
    #   python video_indirici.py https://www.youtube.com/watch?v=XXXXXXXX
    # Verilmezse, program interaktif olarak sorar.
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("İndirmek istediğiniz videonun linkini yapıştırın: ").strip()

    if not url:
        print("Geçerli bir link girmediniz.")
        return

    video_indir(url)


if __name__ == "__main__":
    main()
