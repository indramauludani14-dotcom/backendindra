# ATK Stock App - Backend

Flask REST API untuk Manajemen Stok ATK (Alat Tulis Kantor).

## Fitur

- RESTful API dengan operasi CRUD lengkap
- Validasi input yang ketat
- CORS enabled untuk komunikasi dengan frontend
- In-memory storage (dapat diganti dengan database)
- Error handling yang informatif

## Struktur Data

Setiap item ATK memiliki struktur:

```json
{
  "id": 1,
  "nama": "Pulpen Gel Hitam",
  "jenis": "Alat Tulis",
  "qty": 20
}
```

## API Endpoints

### READ All - GET /api/atk
Mengambil semua data ATK.

**Response:**
```json
[
  {
    "id": 1,
    "nama": "Pulpen Gel Hitam",
    "jenis": "Alat Tulis",
    "qty": 20
  }
]
```

### READ One - GET /api/atk/{id}
Mengambil detail satu item ATK.

**Response:**
```json
{
  "id": 1,
  "nama": "Pulpen Gel Hitam",
  "jenis": "Alat Tulis",
  "qty": 20
}
```

### CREATE - POST /api/atk
Menambahkan item ATK baru.

**Request Body:**
```json
{
  "nama": "Pulpen Gel Hitam",
  "jenis": "Alat Tulis",
  "qty": 20
}
```

**Response:** (201 Created)
```json
{
  "id": 1,
  "nama": "Pulpen Gel Hitam",
  "jenis": "Alat Tulis",
  "qty": 20
}
```

### UPDATE - PUT /api/atk/{id}
Memperbarui item ATK (partial update supported).

**Request Body:**
```json
{
  "nama": "Pulpen Gel Biru",
  "qty": 15
}
```

**Response:**
```json
{
  "id": 1,
  "nama": "Pulpen Gel Biru",
  "jenis": "Alat Tulis",
  "qty": 15
}
```

### DELETE - DELETE /api/atk/{id}
Menghapus item ATK.

**Response:**
```json
{
  "message": "Item berhasil dihapus"
}
```

## Validasi

Backend melakukan validasi:
- `nama`: Harus string dan tidak boleh kosong
- `jenis`: Harus string dan tidak boleh kosong
- `qty`: Harus angka bulat >= 0

## Installation

```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python app.py
```

Server akan berjalan di `http://localhost:5000`

## Teknologi

- **Flask 3.0** - Web Framework
- **Flask-CORS** - Cross-Origin Resource Sharing
- **Python 3.7+** - Programming Language
