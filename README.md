# Logo e-JARR HSAAS daripada poppy

Logo Jabatan Anestesiologi dan Rawatan Rapi, dibina daripada bunga poppy.

## `logo/` (SVG untuk cetakan, PNG untuk slaid dan web)

| Fail | Kandungan |
|---|---|
| `cadangan-1` hingga `cadangan-4` | Lencana "e" + JARR HSAAS, empat susunan (`cadangan-semua.png` untuk banding) |
| `cadangan-4-e1` hingga `cadangan-4-e6` | Cadangan 4 dengan enam variasi "e" (`cadangan-4-e-semua.png` untuk banding) |
| `cadangan-4-m1` hingga `cadangan-4-m4` | Cadangan 4 dengan "e-JARR" sebagai tulisan biasa (`cadangan-4-m-semua.png` untuk banding) |
| `kemas-asal` | Logo asal jabatan, disurih semula dan dikemaskan |
| `kemas-asal-tanpa-lambang` | Sama, tanpa lambang UPM |
| `kemas-ejarr`, `kemas-ejarr-latar-gelap` | Logo asal dikemaskan, ditambah "e-JARR HSAAS" |
| `kemas-ejarr-e`, `kemas-ejarr-e-latar-gelap` | Sama seperti `kemas-ejarr`, dengan huruf "e" menggantikan lambang UPM |
| `ejarr-logo*`, `ejarr-ikon` | Konsep awal: huruf J sebagai batang poppy |
| `ejarr-jabatan-*` | Konsep logo rasmi dengan nama penuh |
| `ejarr-realistik-*` | Konsep poppy realistik (bunga dijana AI) |

Lambang UPM dalam `kemas-asal`, `kemas-ejarr` dan `kemas-ejarr-latar-gelap` diambil daripada imej asal beresolusi rendah. Gantikan dengan fail rasmi sebelum cetakan besar.

## `sumber/`

Skrip penjana. Dari folder itu: `pip install -r requirements.txt && npm install && npm run build`
(Playwright memerlukan Chromium; `monotaip.py` memerlukan pakej sistem `fonts-urw-base35`).

## `intro/`

Intro video 8 saat (`e-JARR-Intro-4K.mp4`, `e-JARR-Intro-1080p.mp4`) dengan logo pilihan `cadangan-4-m2`.
Bina semula: `python3 lapisan.py && node lapisan.js && python3 bunyi.py`, kemudian
`for i in 0 1 2 3; do python3 render.py --bahagian $i 4 & done; wait; bash gabung.sh`
(perlukan opencv-python-headless, scipy, ffmpeg dan playwright).

## `maksud-poppy/`

Video 2 min 37 s, termasuk maksud enam logo modul tentang maksud di sebalik pokok poppy (`Maksud-Poppy-e-JARR.mp4`) dan sari kata (`.srt`).
Skrip animasi disertakan sebagai rujukan; fail narasi, muzik, fon dan ikon tidak disimpan di sini.
