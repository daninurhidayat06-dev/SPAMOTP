# HTTP API Adapter Lab - Modular

Proyek Python modular untuk menguji alur program secara lokal.

## Isi folder

- `main.py`: entry point aplikasi.
- `config.py`: konfigurasi umum.
- `adapters/`: enam adapter layanan dalam mode simulasi.
- `utils/phone.py`: validasi dan normalisasi nomor Indonesia.
- `utils/logger.py`: helper logging.
- `requirements.txt`: dependensi.

## Menjalankan di Ubuntu

```bash
cd MySPAMBot-OTP-Modular
python3 -m venv venv
source venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m py_compile main.py adapters/*.py utils/*.py
python3 main.py
```

## Catatan keamanan

Semua adapter di paket ini hanya mengembalikan hasil simulasi lokal.
Tidak ada endpoint pihak ketiga yang dipanggil, tidak ada OTP yang dikirim,
dan tidak ada akun yang dibuat. Integrasi HTTP nyata hanya boleh ditambahkan
untuk API yang dimiliki atau yang secara eksplisit mengizinkan integrasi,
dengan persetujuan penerima dan pembatasan laju.
