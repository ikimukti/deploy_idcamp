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
- Bahasa UI dashboard Bahasa Indonesia (issue #17); label musim dan judul
  jangan dicampur Inggris lagi, dijaga test kontrak.
- Pillow transitif streamlit terpin 13.0.0 di lockfile kena advisory
  medium GHSA-rr9w-vmjp-9cg9 (ImageMath) tanpa versi fix per 2027-01-01;
  dashboard dan notebook terbukti tidak memakai PIL/ImageMath (test
  kontrak), jadi ini pengecualian bertanggal: cek ulang fix upstream
  paling lambat 2027-01-31 lalu naikkan pin bila sudah ada (issue #19).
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
