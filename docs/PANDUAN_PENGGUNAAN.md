# Panduan Penggunaan Baztech Billing API

Panduan ini menjelaskan cara menjalankan API secara lokal, mencoba endpoint yang tersedia, dan menggunakan helper zona waktu proyek.

## 1. Persiapan

Pastikan Python 3.12 atau lebih baru dan `uv` sudah terpasang. Dari direktori utama repository, pasang dependensi:

```bash
uv sync
```

## 2. Menjalankan server

Jalankan server pengembangan dengan hot reload:

```bash
uv run fastapi dev src/baztech_billing_api/main.py
```

Secara default server tersedia di `http://127.0.0.1:8000`. Hentikan dengan `Ctrl+C`.

Untuk mencoba endpoint dari terminal, gunakan `curl` pada contoh berikut. Jika server berjalan di host atau port berbeda, ganti alamat dasarnya.

## 3. Mengakses dokumentasi interaktif

- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>
- OpenAPI JSON: <http://127.0.0.1:8000/openapi.json>

Pada Swagger UI, pilih endpoint, tekan **Try it out**, lalu **Execute** untuk mengirim request.

## 4. Endpoint yang tersedia

### Informasi aplikasi

```bash
curl http://127.0.0.1:8000/
```

Contoh response:

```json
{
  "app": "Baztech Billing Api",
  "version": "0.1.0",
  "environment": "development",
  "description": "Sistem API untuk pengelolaan data pelanggan dan tagihan bulanan internet.",
  "docs_url": "/docs",
  "redoc_url": "/redoc"
}
```

Nilai nama, versi, dan deskripsi aplikasi dibaca dari bagian `[project]` di `pyproject.toml`. Nilai `environment` saat ini menggunakan default `development`.

### Pemeriksaan kesehatan server

```bash
curl http://127.0.0.1:8000/health
```

Contoh response (nilai uptime dan timestamp berubah):

```json
{
  "status": "ok",
  "uptime_seconds": 12.34,
  "timestamp": "2026-12-11T22:42:12.377605+07:00"
}
```

`timestamp` berisi waktu saat request diproses dengan zona waktu yang dideteksi dari lingkungan server. Endpoint ini memeriksa bahwa aplikasi merespons; endpoint ini belum memeriksa koneksi database atau layanan eksternal.

### Pelanggan

```bash
curl http://127.0.0.1:8000/api/v1/pelanggan/
```

Response saat ini:

```json
{"test": "test Pelanggan"}
```

### Tagihan

```bash
curl http://127.0.0.1:8000/api/v1/tagihan/
```

Response saat ini:

```json
{"test": "test Tagihan"}
```

Endpoint pelanggan dan tagihan masih berupa placeholder. Belum tersedia operasi untuk membuat, membaca berdasarkan ID, mengubah, menghapus, ataupun menyimpan data.

## 5. Menggunakan helper zona waktu

`ZoneCode` tersedia dari modul `baztech_billing_api.helper`. Pilihan zona waktu yang didukung adalah `UTC`, `WIB`, `WITA`, dan `WIT`.

```python
from datetime import datetime

from baztech_billing_api.helper import ZoneCode

now_utc = datetime.now(ZoneCode.UTC.tz)
now_wib = ZoneCode.WIB.convert(now_utc)

print(now_utc)
print(now_wib)
```

`convert()` menerima `datetime` yang sudah memiliki informasi zona waktu (timezone-aware). Untuk nilai tanpa zona waktu (naive), helper akan melempar `ValueError`.

Untuk memilih zona berdasarkan konfigurasi zona waktu server:

```python
from baztech_billing_api.helper import ZoneCode

server_zone = ZoneCode.from_server()
print(server_zone.name)
```

Deteksi menggunakan nama zona IANA server jika cocok dengan pilihan yang didukung, atau offset UTC server (`UTC+00:00`, `UTC+07:00`, `UTC+08:00`, dan `UTC+09:00`). Offset lain akan menggunakan `UTC`. Zona waktu ini ditentukan di sisi server; API belum menerima pilihan zona waktu dari klien.

## 6. Struktur kode terkait

- `src/baztech_billing_api/main.py`: membuat aplikasi FastAPI dan mendaftarkan router.
- `src/baztech_billing_api/routers/system.py`: endpoint `/` dan `/health`.
- `src/baztech_billing_api/routers/pelanggan.py`: endpoint pelanggan.
- `src/baztech_billing_api/routers/tagihan.py`: endpoint tagihan.
- `src/baztech_billing_api/helper/time.py`: enum dan konversi zona waktu.
- `src/baztech_billing_api/core/config.py`: memuat nama, versi, dan deskripsi dari `pyproject.toml`.
