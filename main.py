"""Berkas ringkas ini menyimpan satu baris entry ke folder output."""

from pathlib import Path

muatan_baris = "We saved one field: 'N/A.' Your visa application is now also N/A."

tujuan = Path("/output/entry.txt")
tujuan.parent.mkdir(parents=True, exist_ok=True)
tujuan.write_text(muatan_baris + "\n", encoding="utf-8")
