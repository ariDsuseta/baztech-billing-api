# Baztech Billing API

API berbasis FastAPI untuk pengelolaan pelanggan dan tagihan bulanan layanan internet Baztech. Proyek ini masih dalam tahap awal: endpoint pelanggan dan tagihan saat ini merupakan placeholder dan belum terhubung ke database atau logika bisnis.

## Teknologi

- Python 3.12 atau lebih baru
- FastAPI
- Pydantic
- [uv](https://docs.astral.sh/uv/) untuk pengelolaan proyek dan dependensi

## Menjalankan aplikasi

Pastikan Python 3.12+ dan `uv` sudah tersedia, lalu jalankan dari direktori proyek:

```bash
uv sync
uv run fastapi dev src/baztech_billing_api/main.py
```

Server pengembangan FastAPI secara default tersedia di `http://127.0.0.1:8000`.

## Endpoint saat ini

| Method | Path | Keterangan |
| --- | --- | --- |
| `GET` | `/` | Informasi nama aplikasi, versi, dan tautan dokumentasi API |
| `GET` | `/health` | Status server, waktu aktif, dan timestamp |
| `GET` | `/api/v1/pelanggan/` | Placeholder endpoint pelanggan |
| `GET` | `/api/v1/tagihan/` | Placeholder endpoint tagihan |

Dokumentasi interaktif tersedia di `/docs`, dan dokumentasi ReDoc di `/redoc`.

## Struktur proyek

```text
src/baztech_billing_api/
├── core/        # Konfigurasi aplikasi
├── metadata/    # Metadata tag untuk dokumentasi OpenAPI
├── routers/     # Endpoint system, pelanggan, dan tagihan
└── main.py      # Pembuatan aplikasi FastAPI dan registrasi router
```
