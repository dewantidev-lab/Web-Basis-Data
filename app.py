from flask import Flask, render_template, request, redirect, url_for
from dal import *
from unit_of_work import transaksi_penjualan

app = Flask(__name__)

# ================= HOME =================
@app.route("/")
def index():
    return render_template("index.html")


# ================= PELANGGAN =================
@app.route("/pelanggan", methods=["GET", "POST"])
def pelanggan():
    if request.method == "POST":
        tambah_pelanggan(
            request.form["id"],
            request.form["nama"],
            request.form["telp"],
            request.form["alamat"]
        )
        return redirect(url_for("pelanggan"))

    data = tampil_pelanggan()
    return render_template("pelanggan.html", data=data)


# ================= TAMBAH STOK (SP) =================
@app.route("/stok", methods=["GET", "POST"])
def stok():
    if request.method == "POST":
        tambah_stok_sp(
            request.form["kode"],
            int(request.form["jumlah"])
        )
        return redirect(url_for("stok"))

    return render_template("stok.html")


# ================= CEK HARGA (FUNCTION) =================
@app.route("/harga", methods=["GET", "POST"])
def harga():
    harga = None
    if request.method == "POST":
        harga = get_harga_produk(request.form["kode"])
    return render_template("harga.html", harga=harga)


# ================= VIEW TRANSAKSI =================
@app.route("/view-transaksi")
def view_transaksi():
    data = lihat_view_transaksi()
    return render_template("view_transaksi.html", data=data)


# ================= TRANSAKSI (UNIT OF WORK) =================
@app.route("/transaksi", methods=["GET", "POST"])
def transaksi():
    error = None
    if request.method == "POST":
        try:
            transaksi_penjualan(
                request.form["no"],
                request.form["tgl"],
                request.form["pel"],
                request.form["peg"],
                request.form["kode"],
                int(request.form["jumlah"]),
                request.form["id_bayar"],
                request.form["metode"]
            )
            return redirect(url_for("view_transaksi"))
        except Exception as e:
            error = str(e)

    return render_template("transaksi.html", error=error)


if __name__ == "__main__":
    app.run(debug=True)