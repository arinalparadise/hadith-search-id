"""Pencarian hadis sederhana berdasarkan kata kunci bahasa Indonesia.

Contoh pemakaian:
    python hadith_search.py niat
    python hadith_search.py dengki
"""

import json
import sys
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "hadits.json"


def muat_hadits(path: Path = DATA_PATH) -> list[dict]:
    """Membaca daftar hadis dari berkas JSON."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def cari(kata_kunci: str, daftar: list[dict]) -> list[dict]:
    """Mencari hadis yang kata kunci atau terjemahannya memuat kata_kunci."""
    kata = kata_kunci.lower()
    hasil = []
    for hadis in daftar:
        di_kata_kunci = any(kata in k.lower() for k in hadis["kata_kunci"])
        di_terjemah = kata in hadis["terjemah"].lower()
        if di_kata_kunci or di_terjemah:
            hasil.append(hadis)
    return hasil


def tampilkan(hadis: dict) -> None:
    print(f"[{hadis['kitab']} no. {hadis['nomor']}] ({hadis['derajat']})")
    print(hadis["arab"])
    print(hadis["terjemah"])
    print()


def main() -> None:
    if len(sys.argv) < 2:
        print("Pemakaian: python hadith_search.py <kata kunci>")
        return
    kata_kunci = " ".join(sys.argv[1:])
    hasil = cari(kata_kunci, muat_hadits())
    if not hasil:
        print(f"Tidak ditemukan hadis dengan kata kunci: {kata_kunci}")
        return
    print(f"Ditemukan {len(hasil)} hadis:\n")
    for hadis in hasil:
        tampilkan(hadis)


if __name__ == "__main__":
    main()
