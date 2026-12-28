# Belajar Python Part 19: Membuat API Sederhana dengan Flask

Proyek Sistem Manajemen Barang dari Part 15, ditambah REST API untuk operasi CRUD data barang.

## Cara Menjalankan

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Buka `http://127.0.0.1:5000` di browser.

## Endpoint API

| Metode | Alamat | Fungsi |
|---|---|---|
| GET | `/api/barang` | Mengambil semua barang |
| GET | `/api/barang/<id>` | Mengambil satu barang |
| POST | `/api/barang` | Menambah barang |
| PUT | `/api/barang/<id>` | Mengubah barang |
| DELETE | `/api/barang/<id>` | Menghapus barang |

## Contoh Penggunaan dengan curl

```bash
curl http://127.0.0.1:5000/api/barang

curl -X POST http://127.0.0.1:5000/api/barang \
  -H "Content-Type: application/json" \
  -d '{"nama": "Mouse Wireless", "harga": 85000, "stok": 12}'

curl -X PUT http://127.0.0.1:5000/api/barang/1 \
  -H "Content-Type: application/json" \
  -d '{"stok": 20}'

curl -X DELETE http://127.0.0.1:5000/api/barang/1
```

## Catatan

API ini belum memiliki autentikasi. Siapa pun yang mengetahui alamatnya bisa mengubah dan menghapus data. Autentikasi akan dibahas di Part 20.
