# Berkontribusi

Terima kasih sudah mau membantu. Repo ini dashboard Streamlit analisis
bike-sharing; lihat README.md untuk cara menjalankan.

## Melaporkan masalah / mengusulkan fitur

Pakai template issue di `.github/ISSUE_TEMPLATE/` (bug, fitur, atau audit).
Sertakan bukti yang bisa dicek ulang: path file dan nomor baris, output
perintah, versi Python/paket, dan langkah reproduksi. Klaim tanpa bukti akan
diminta dilengkapi dulu.

## Mengirim perubahan

1. Buat branch dari `main`.
2. Jaga perubahan sekecil mungkin dan jelaskan alasannya.
3. Jalankan `python -m py_compile dashboard/dashboard.py` dan
   `python -m unittest discover -s tests -v`, tempel hasilnya di PR.
4. Jangan commit secret/token, dan jangan menghapus atribusi dataset di
   `data/Readme.txt`.
