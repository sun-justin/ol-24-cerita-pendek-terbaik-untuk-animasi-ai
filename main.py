#!/usr/bin/env python3
"""Entry for make.fun bounty: Cerita Pendek Terbaik untuk Animasi AI.

Writes the short story (Bahasa Indonesia) to /output/entry.txt.
Stdlib only.
"""

import os

ENTRY = """Di ujung gang, ada warung kopi milik Pak Tono yang tak pernah tutup. Setiap malam, lampu kuningnya menyala untuk satu pelanggan terakhir: seorang anak kecil yang datang membawa dua gelas kosong. "Satu untuk Bapak," katanya, "yang sudah di surga." Pak Tono tak pernah bertanya. Ia menuangkan kopi panas, menaruhnya di meja seberang yang tak pernah disentuh, dan mendengarkan anak itu bercerita tentang ayahnya sampai gelasnya dingin dan uapnya hilang. Malam itu, untuk pertama kalinya, anak itu tidak datang. Pak Tono menunggu hingga subuh, lampu kuning itu tetap menyala, gelas kedua tetap kosong. Pagi harinya, ia menemukan secarik kertas di meja: "Terima kasih, Pak. Bapak bilang kopinya enak. Sekarang giliran saya yang menunggunya." Sejak hari itu, warung itu menyalakan dua lampu — satu untuk yang datang, satu untuk yang menunggu."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
