# Logo e-JARR HSAAS daripada poppy

Logo Jabatan Anestesiologi dan Rawatan Rapi, dibina daripada bunga poppy.

## `logo/` (SVG untuk cetakan, PNG untuk slaid dan web)

| Fail | Kandungan |
|---|---|
| `kemas-asal` | Logo asal jabatan, disurih semula dan dikemaskan |
| `kemas-asal-tanpa-lambang` | Sama, tanpa lambang UPM |
| `kemas-ejarr`, `kemas-ejarr-latar-gelap` | Logo asal dikemaskan, ditambah "e-JARR HSAAS" |
| `ejarr-logo*`, `ejarr-ikon` | Konsep awal: huruf J sebagai batang poppy |
| `ejarr-jabatan-*` | Konsep logo rasmi dengan nama penuh |
| `ejarr-realistik-*` | Konsep poppy realistik (bunga dijana AI) |

Lambang UPM dalam fail `kemas-*` diambil daripada imej asal beresolusi rendah. Gantikan dengan fail rasmi sebelum cetakan besar.

## `sumber/`

Skrip penjana. Dari folder itu: `pip install -r requirements.txt && npm install && npm run build`
(Playwright memerlukan Chromium).
