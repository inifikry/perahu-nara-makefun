#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Program ini menulis satu cerita pendek orisinal berbahasa Indonesia
ke /output/entry.txt. Cerita ditulis sebagai konstanta di dalam file ini:
deterministik, tanpa dependensi eksternal, tanpa akses jaringan, dan
tanpa membaca file apa pun di luar repo.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Cerita: "Perahu Terakhir Nara" — seorang anak melipat surat-surat
# kakeknya menjadi perahu kertas, dan menemukan ke mana perahu itu pergi.
STORY = """Nara, delapan tahun, melipat surat-surat kakeknya yang sudah tiada menjadi perahu kertas. Setiap hujan turun, ia melepas satu perahu ke selokan depan rumah, menontonnya berlayar melewati warung Bu Sari, menyelip di bawah jembatan bambu, lalu hilang di tikungan.

Suatu sore ia mengikuti satu perahu sampai ke rumah paling ujung. Di beranda, lelaki tua bernama Pak Darma menjaring perahu-perahu itu dengan saringan teh. Di dalam, istrinya terbaring di dekat jendela, tersenyum setiap kali sebuah surat dibacakan keras-keras.

"Kakekmu menulis surat yang bagus," kata Pak Darma.

Nara pulang, mengambil selembar kertas kosong dan menulis: "Besok aku datang lagi." Ia melipatnya rapi-rapi. Kali ini perahu itu tidak ia lepaskan ke selokan. Ia antar sendiri.
"""


def main() -> None:
    text = STORY
    assert 1 <= len(text) <= 1000, "cerita harus 1-1000 karakter"
    assert text.strip(), "cerita tidak boleh hanya whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

