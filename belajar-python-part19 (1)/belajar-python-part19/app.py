# app.py
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from database import get_db, init_db, close_db

app = Flask(__name__)
app.config["SECRET_KEY"] = "ganti-dengan-kunci-rahasia-kamu"  # diperlukan untuk flash message
app.teardown_appcontext(close_db)

with app.app_context():
    init_db()


# ---------- Helper ----------

def baris_ke_dict(row):
    return {
        "id": row["id"],
        "nama": row["nama"],
        "harga": row["harga"],
        "stok": row["stok"],
    }


def validasi_barang(data):
    nama = str(data.get("nama", "")).strip()

    try:
        harga = float(data.get("harga"))
        stok = int(data.get("stok"))
    except (TypeError, ValueError):
        return None, "harga dan stok harus berupa angka"

    if not nama:
        return None, "nama wajib diisi"
    if harga < 0 or stok < 0:
        return None, "harga dan stok tidak boleh negatif"

    return {"nama": nama, "harga": harga, "stok": stok}, None


# ---------- Halaman Web ----------

@app.route("/")
def index():
    rows = get_db().execute("SELECT * FROM produk ORDER BY id").fetchall()
    return render_template("index.html", produk=rows)


@app.route("/tambah", methods=["GET", "POST"])
def tambah():
    if request.method == "POST":
        hasil, error = validasi_barang(request.form)
        if error:
            flash(error, "error")
            return redirect(url_for("tambah"))

        db = get_db()
        db.execute(
            "INSERT INTO produk (nama, harga, stok) VALUES (?, ?, ?)",
            (hasil["nama"], hasil["harga"], hasil["stok"]),
        )
        db.commit()
        flash("Barang berhasil ditambahkan.", "success")
        return redirect(url_for("index"))

    return render_template("tambah.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    db = get_db()
    row = db.execute("SELECT * FROM produk WHERE id = ?", (id,)).fetchone()
    if row is None:
        flash("Barang tidak ditemukan.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        hasil, error = validasi_barang(request.form)
        if error:
            flash(error, "error")
            return redirect(url_for("edit", id=id))

        db.execute(
            "UPDATE produk SET nama = ?, harga = ?, stok = ? WHERE id = ?",
            (hasil["nama"], hasil["harga"], hasil["stok"], id),
        )
        db.commit()
        flash("Barang berhasil diperbarui.", "success")
        return redirect(url_for("index"))

    return render_template("edit.html", produk=row)


@app.route("/hapus/<int:id>")
def hapus(id):
    db = get_db()
    db.execute("DELETE FROM produk WHERE id = ?", (id,))
    db.commit()
    flash("Barang berhasil dihapus.", "success")
    return redirect(url_for("index"))


# ---------- REST API (Part 19) ----------

@app.route("/api/barang", methods=["GET"])
def api_daftar_barang():
    rows = get_db().execute("SELECT * FROM produk ORDER BY id").fetchall()
    return jsonify([baris_ke_dict(r) for r in rows]), 200


@app.route("/api/barang/<int:id>", methods=["GET"])
def api_detail_barang(id):
    row = get_db().execute("SELECT * FROM produk WHERE id = ?", (id,)).fetchone()
    if row is None:
        return jsonify({"pesan": "Barang tidak ditemukan"}), 404
    return jsonify(baris_ke_dict(row)), 200


@app.route("/api/barang", methods=["POST"])
def api_tambah_barang():
    data = request.get_json(silent=True) or {}
    hasil, error = validasi_barang(data)
    if error:
        return jsonify({"pesan": error}), 400

    db = get_db()
    cur = db.execute(
        "INSERT INTO produk (nama, harga, stok) VALUES (?, ?, ?)",
        (hasil["nama"], hasil["harga"], hasil["stok"]),
    )
    db.commit()
    return jsonify({"id": cur.lastrowid, **hasil}), 201


@app.route("/api/barang/<int:id>", methods=["PUT"])
def api_ubah_barang(id):
    db = get_db()
    row = db.execute("SELECT * FROM produk WHERE id = ?", (id,)).fetchone()
    if row is None:
        return jsonify({"pesan": "Barang tidak ditemukan"}), 404

    data = request.get_json(silent=True) or {}
    hasil, error = validasi_barang({**baris_ke_dict(row), **data})
    if error:
        return jsonify({"pesan": error}), 400

    db.execute(
        "UPDATE produk SET nama = ?, harga = ?, stok = ? WHERE id = ?",
        (hasil["nama"], hasil["harga"], hasil["stok"], id),
    )
    db.commit()
    return jsonify({"id": id, **hasil}), 200


@app.route("/api/barang/<int:id>", methods=["DELETE"])
def api_hapus_barang(id):
    db = get_db()
    cur = db.execute("DELETE FROM produk WHERE id = ?", (id,))
    db.commit()
    if cur.rowcount == 0:
        return jsonify({"pesan": "Barang tidak ditemukan"}), 404
    return jsonify({"pesan": "Barang berhasil dihapus"}), 200


if __name__ == "__main__":
    app.run(debug=True)
