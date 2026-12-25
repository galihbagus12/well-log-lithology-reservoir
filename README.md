# Integrated Well Log & Reservoir Lithology

![Project banner](assets/banner.svg)

Satu repo terpadu untuk **klasifikasi litologi well log, visualisasi kurva & litologi, serta analisis reservoir litologi** — hasil penggabungan 4 repo terpisah menjadi satu project yang utuh.

## Visualisasi Litologi Gabungan

![Integrated well log and lithology overview](assets/figures/unified_lithology_overview.png)

*Empat sumur dari empat modul dalam satu tampilan: track GR (hijau, cutoff 75 API), RHOB (merah), dan kolom litologi. Dibuat oleh [`src/visualize_unified_lithology.py`](src/visualize_unified_lithology.py).*

![Lithology distribution across modules](assets/figures/unified_lithology_statistics.png)

*Distribusi kelas litologi lintas keempat modul (2.504 sampel kedalaman).*

### Menampilkan / memperbarui visualisasi

```bash
pip install numpy pandas matplotlib openpyxl
python src/visualize_unified_lithology.py
```

Output:
- `assets/figures/unified_lithology_overview.png`
- `assets/figures/unified_lithology_statistics.png`

Aturan klasifikasi litologi pada visualisasi gabungan mengikuti cutoff dari notebook asli:
`GR ≤ 75 API → Sand/Siltstone`, `GR > 75 API → Shale`, `Vp < 2500 m/s → Coal`, `Vp ≥ 4000 m/s → Carbonate` (dengan `GR > 75` pada interval karbonat → `Shaly Carbonate`). Label litologi pada modul 01 memakai label aktual dari dataset, warna mengikuti `Litho_Nomenclature_Kingdom.xlsx`.

## Struktur Repo

| Folder | Asal repo | Isi |
|---|---|---|
| `modules/01_well_log_lithology_classification/` | `well-log-lithology-classification` | Preprocessing LAS/CSV/Excel, imputasi missing value, klasifikasi litologi KNN & Random Forest (`LITHOLOGY_GEOLINK`), 13 notebook |
| `modules/02_w1_well_log_visualization/` | `w1-well-log-visualization` | Visualisasi & interpretasi 5 kurva sumur W1 dengan Pandas/Plotly, 3 notebook |
| `modules/03_geores_reservoir_lithology/` | `geores-reservoir-lithology` | Klasifikasi litologi & porositas reservoir, cutoff GR/Vp/LLD, unified carbonate, prediksi MBU-01, 9 notebook |
| `modules/04_adwl_reservoir/` | `adwl-reservoir` | Analisis sumur reservoir ADWL, zona interest, substitusi fluida Gassmann, 5 notebook |
| `src/` | **baru** | `visualize_unified_lithology.py` — visualisasi litologi gabungan |
| `assets/` | gabungan + **baru** | Banner utama dan seluruh figure dari 4 modul + 2 figure gabungan |

Setiap folder modul mempertahankan struktur aslinya (data + notebook + `README.md` + `requirements.txt` + `assets/`), sehingga semua path relatif di notebook tetap berfungsi.

## Cara menjalankan notebook

```bash
pip install -r requirements.txt
# jalankan jupyter dari folder modul yang diinginkan agar path data relatif tetap benar
cd modules/01_well_log_lithology_classification
jupyter notebook
```

Lakukan hal yang sama untuk `02_w1_well_log_visualization`, `03_geores_reservoir_lithology`, dan `04_adwl_reservoir`.

## Figure per modul

| Modul | Figure |
|---|---|
| 01 | [Kurva LAS 25_11_19](modules/01_well_log_lithology_classification/assets/figures/well_25_11_19_las_curves.png) · [Synthetic well log](modules/01_well_log_lithology_classification/assets/figures/synthetic_well_log_01.png) |
| 02 | [W1 log curves](modules/02_w1_well_log_visualization/assets/figures/w1_log_curves.png) |
| 03 | [Synthetic Geores logs](modules/03_geores_reservoir_lithology/assets/figures/synthetic_geores_logs.png) |
| 04 | [Synthetic ADWL well](modules/04_adwl_reservoir/assets/figures/synthetic_adwl_well.png) |

## Catatan data

- Sebagian data bersifat **sintetis** (seed tetap 2026) untuk keperluan pembelajaran dan reproducible demo, bukan pengukuran lapangan nyata.
- Notebook Output dibersihkan agar ukuran repo tetap ringan; jalankan ulang notebook untuk menghasilkan plot.
- Riwayat penggabungan dan pemetaan file lama → baru ada di [`MERGE_MANIFEST.md`](MERGE_MANIFEST.md).
