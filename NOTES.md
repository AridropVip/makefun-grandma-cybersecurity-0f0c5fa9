# NOTES — u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9

- Bounty: Explain Your Job to Grandma in One Line
- Deadline: 2026-12-20 07:05 WIB
- Judul usulan: Cybersecurity, Explained With Chairs
- Repo usulan: AridropVip/makefun-grandma-cybersecurity-0f0c5fa9
- Cap: 1 kalimat, maks 25 kata; gate 1-200 karakter

## Teks final

> Grandma, I'm a cybersecurity analyst: I lock the company's computer doors, then spend all day catching coworkers propping them open with chairs.

- Karakter: 144 (gate maks 200)
- Kata: 22 (maks 25)
- Satu baris: ya (tanpa newline di file output)
- Deterministik, tanpa dependensi/jaringan/secret: ya (main.py hanya menulis teks tetap)

## Validasi lokal

LULUS: `python3 main.py` exit 0; `output/entry.txt` = 144 karakter, 22 kata, satu baris, dalam gate 200 dan maks 25 kata; deterministik (2x jalan, byte sama: True). Di grader menulis ke `/output/entry.txt`.
