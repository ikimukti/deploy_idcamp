# Bike Sharing Data Analysis Dashboard 🚴‍♂️

Dashboard Streamlit untuk analisis data bike-sharing, menjawab dua pertanyaan
bisnis utama:

1. Bagaimana pola sewa sepeda berubah berdasarkan musim?
2. Bagaimana pengaruh suhu (temperature) terhadap jumlah sewa sepeda?

## Status

Proyek analisis/pembelajaran (dibuat 2023). Dashboard dan notebook ada di repo
ini; tidak ada URL deployment publik yang tercatat di repo.

## Struktur

- `dashboard/dashboard.py` — aplikasi Streamlit.
- `dashboard/main_data.csv` — data turunan gabungan data per jam dan harian
  yang dibaca dashboard (17.379 baris).
- `notebook.ipynb` — notebook analisis.
- `data/day.csv`, `data/hour.csv` — dataset sumber (731 baris harian,
  17.379 baris per jam).
- `data/Readme.txt` — keterangan dan atribusi dataset.

## Kamus data singkat

- Kolom sufiks `_hourly` di `dashboard/main_data.csv` berasal dari
  `data/hour.csv` (per jam); sufiks `_daily` dari `data/day.csv` (per hari,
  nilainya berulang untuk tiap jam pada tanggal yang sama). Dashboard hanya
  memakai kolom `_hourly`: `season_hourly`, `temp_hourly`, `cnt_hourly`.
- `season`: 1=Spring, 2=Summer, 3=Fall, 4=Winter. Catatan: `data/Readme.txt`
  baris 67 menulis "1:springer" — itu typo dokumen upstream, maksudnya Spring;
  file upstream tidak diubah agar asal-usul dataset jelas.
- `temp` ternormalisasi (nilai asli dibagi 41, `data/Readme.txt` baris 79);
  dashboard menampilkannya kembali dalam °C.

## Menjalankan dashboard

Dari root repo (Python 3.14, stack terpin di `requirements.txt`):

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run dashboard/dashboard.py
```

## Menjalankan notebook

Notebook memakai plotly yang tidak dibutuhkan dashboard, jadi kebutuhan
notebook terpisah (stack dashboard + plotly):

```bash
pip install -r requirements-notebook.txt
```

## Data dan atribusi

Dataset adalah data publik Capital Bikeshare (Washington D.C., 2011-2012)
yang diagregasi per jam dan per hari, disiapkan oleh Hadi Fanaee-T (LIAAD,
University of Porto). Pemakaian dataset dalam publikasi wajib menyitasi
publikasi yang tercantum di `data/Readme.txt`.

## Lisensi

Kode di repo ini berlisensi MIT (lihat `LICENSE`). Dataset mengikuti ketentuan
atribusi/sitasi di `data/Readme.txt`.
