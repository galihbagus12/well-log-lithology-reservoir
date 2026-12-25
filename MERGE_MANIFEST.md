# Merge Manifest

Repo terpadu `well-log-lithology-reservoir` dibentuk dari 4 repo sebelumnya (semua berada di akun `galihbagus12`, branch `main`, masing-masing 1 commit awal). Seluruh file dipindahkan apa adanya ke folder modul masing-masing tanpa penghapusan isi.

| Repo lama | Commit terakhir | Folder baru | Jumlah file |
|---|---|---|---:|
| `well-log-lithology-classification` | `16b879e` | `modules/01_well_log_lithology_classification/` | 30 |
| `w1-well-log-visualization` | `ae086ca` | `modules/02_w1_well_log_visualization/` | 13 |
| `geores-reservoir-lithology` | `2d121af` | `modules/03_geores_reservoir_lithology/` | 36 |
| `adwl-reservoir` | `6d02cc7` | `modules/04_adwl_reservoir/` | 18 |

## Konten baru hasil penggabungan

- `README.md` — dokumentasi terpadu + visualisasi litologi gabungan
- `assets/banner.svg` — banner utama repo terpadu
- `src/visualize_unified_lithology.py` — skrip reproducible untuk visualisasi litologi lintas 4 modul
- `assets/figures/unified_lithology_overview.png` — 4 sumur (GR, RHOB, kolom litologi)
- `assets/figures/unified_lithology_statistics.png` — distribusi litologi lintas modul
- `assets/figures/<module_prefix>_<filename>.png` — salinan figure dari tiap modul untuk galeri root

## Penghapusan repo lama

Keempat repo lama dihapus dari GitHub **setelah** repo terpadu terverifikasi berisi seluruh file di atas.
