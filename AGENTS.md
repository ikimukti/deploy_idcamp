# AGENTS.md

Repo ini adalah dashboard Streamlit analisis data bike-sharing plus notebook
analisisnya. Baca README.md dulu untuk tujuan, struktur, dan cara menjalankan.

## Aturan kerja

- Jalankan dashboard dari root repo: `streamlit run dashboard/dashboard.py`.
- Dependensi dashboard ada di `requirements.txt` (pandas, matplotlib,
  seaborn, streamlit), terpin persis ke stack teruji Python 3.14 sejak
  2026-12-31 (issue #19); transitif dashboard terpin di
  `requirements.lock.txt`. Kebutuhan notebook terpisah di
  `requirements-notebook.txt` (stack dashboard + plotly, issue #17).
  Perbarui pin hanya sesudah instalasi bersih + test + smoke dashboard lolos.
- `data/day.csv` dan `data/hour.csv` adalah dataset publik Capital Bikeshare
  2011-2012; atribusi dan kewajiban sitasi ada di `data/Readme.txt`. Jangan
  menghapus atribusi itu.
- `dashboard/main_data.csv` adalah data turunan hasil gabungan data harian dan
  per jam. Bila mengubahnya, jelaskan cara membuatnya ulang; script pembuatnya
  saat ini belum ada di repo.
- Jangan commit secret, token, `.env`, atau `.streamlit/secrets.toml`.
- Jangan menonaktifkan proteksi CORS/XSRF Streamlit tanpa alasan tertulis.
- Setiap temuan/issue wajib menyertakan bukti: path file dan nomor baris,
  output perintah, atau langkah reproduksi.
- Verifikasi perubahan dengan `python -m py_compile dashboard/dashboard.py`
  dan `python -m unittest discover -s tests -v`. Klaim dashboard jalan hanya
  bila benar-benar dijalankan.
