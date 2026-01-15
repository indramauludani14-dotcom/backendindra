from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory "database"
items = [
    {"id": 1, "nama": "Pulpen Gel Hitam", "jenis": "Alat Tulis", "qty": 20},
    {"id": 2, "nama": "Kertas HVS A4", "jenis": "Kertas", "qty": 10},
]
next_id = 3

def is_positive_int(value):
    try:
        n = int(value)
        return n >= 0
    except:
        return False

def validate_payload(payload, for_update=False):
    """
    for_update=True => payload boleh parsial (hanya field yang diubah)
    """
    allowed = {"nama", "jenis", "qty"}
    if not isinstance(payload, dict):
        return "Body harus JSON object."

    unknown_keys = set(payload.keys()) - allowed
    if unknown_keys:
        return f"Field tidak dikenal: {', '.join(sorted(unknown_keys))}"

    if not for_update:
        # create: semua wajib ada
        for key in ["nama", "jenis", "qty"]:
            if key not in payload:
                return f"Field '{key}' wajib ada."

    if "nama" in payload:
        if not isinstance(payload["nama"], str) or not payload["nama"].strip():
            return "Field 'nama' harus string dan tidak boleh kosong."

    if "jenis" in payload:
        if not isinstance(payload["jenis"], str) or not payload["jenis"].strip():
            return "Field 'jenis' harus string dan tidak boleh kosong."

    if "qty" in payload:
        if not is_positive_int(payload["qty"]):
            return "Field 'qty' harus angka bulat >= 0."

    return None

def find_item(item_id):
    for it in items:
        if it["id"] == item_id:
            return it
    return None

@app.get("/api/atk")
def get_all():
    return jsonify(items), 200

@app.post("/api/atk")
def create():
    global next_id
    payload = request.get_json(silent=True)
    err = validate_payload(payload, for_update=False)
    if err:
        return jsonify({"message": err}), 400

    new_item = {
        "id": next_id,
        "nama": payload["nama"].strip(),
        "jenis": payload["jenis"].strip(),
        "qty": int(payload["qty"]),
    }
    next_id += 1
    items.append(new_item)
    return jsonify(new_item), 201

@app.get("/api/atk/<int:item_id>")
def get_one(item_id):
    it = find_item(item_id)
    if not it:
        return jsonify({"message": "Item tidak ditemukan."}), 404
    return jsonify(it), 200

@app.put("/api/atk/<int:item_id>")
def update(item_id):
    it = find_item(item_id)
    if not it:
        return jsonify({"message": "Item tidak ditemukan."}), 404

    payload = request.get_json(silent=True)
    err = validate_payload(payload, for_update=True)
    if err:
        return jsonify({"message": err}), 400

    # only update provided fields
    if "nama" in payload:
        it["nama"] = payload["nama"].strip()
    if "jenis" in payload:
        it["jenis"] = payload["jenis"].strip()
    if "qty" in payload:
        it["qty"] = int(payload["qty"])

    return jsonify(it), 200

@app.delete("/api/atk/<int:item_id>")
def delete(item_id):
    it = find_item(item_id)
    if not it:
        return jsonify({"message": "Item tidak ditemukan."}), 404

    items.remove(it)
    return jsonify({"message": "Item berhasil dihapus"}), 200

# For local development
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
