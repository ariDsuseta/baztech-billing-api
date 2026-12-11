# Baztech Billing API

REST API berbasis FastAPI untuk data pelanggan dan tagihan bulanan internet Baztech. Proyek ini masih dalam tahap awal: endpoint pelanggan dan tagihan belum terhubung ke database atau logika bisnis, sehingga responsnya masih berupa contoh.

## Mulai cepat

Persyaratan: Python 3.12+ dan [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run fastapi dev src/baztech_billing_api/main.py
```

Server berjalan di `http://127.0.0.1:8000`. Buka `http://127.0.0.1:8000/docs` untuk mencoba endpoint melalui Swagger UI.

## Endpoint

| Method | Path | Keterangan |
| --- | --- | --- |
| `GET` | `/` | Informasi aplikasi dan tautan dokumentasi |
| `GET` | `/health` | Status server, uptime, dan timestamp dengan zona waktu server |
| `GET` | `/api/v1/pelanggan/` | Respons contoh pelanggan (belum terhubung ke penyimpanan data) |
| `GET` | `/api/v1/tagihan/` | Respons contoh tagihan (belum terhubung ke penyimpanan data) |

Dokumentasi API tersedia di `/docs` (Swagger UI) dan `/redoc` (ReDoc).

## Dokumentasi

Lihat [Panduan penggunaan API](docs/PANDUAN_PENGGUNAAN.md) untuk langkah menjalankan server, contoh request dan response, serta cara memakai helper zona waktu.
