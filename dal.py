from sqlalchemy import create_engine, text
from config import DATABASE_URL

engine = create_engine(DATABASE_URL, echo=True, future=True)

def tambah_pelanggan(idp, nama, telp, alamat):
    with engine.connect() as conn:
        conn.execute(text("""
            INSERT INTO pelanggan VALUES (:idp, :nama, :telp, :alamat)
        """), {"idp": idp, "nama": nama, "telp": telp, "alamat": alamat})
        conn.commit()

def tampil_pelanggan():
    with engine.connect() as conn:
        res = conn.execute(text("SELECT * FROM pelanggan"))
        return res.fetchall()

def update_pelanggan(idp, nama, telp, alamat):
    with engine.connect() as conn:
        conn.execute(text("""
            UPDATE pelanggan 
            SET nama_pelanggan=:nama, no_telp=:telp, alamat=:alamat
            WHERE ID_pelanggan=:idp
        """), {"idp": idp, "nama": nama, "telp": telp, "alamat": alamat})
        conn.commit()

def hapus_pelanggan(idp):
    with engine.connect() as conn:
        conn.execute(text("""
            DELETE FROM pelanggan WHERE ID_pelanggan=:idp
        """), {"idp": idp})
        conn.commit()

def tambah_produk(kode, nama, kategori, supplier, harga, stok):
    with engine.connect() as conn:
        conn.execute(text("""
            INSERT INTO produk VALUES (:kode, :nama, :kategori, :supplier, :harga, :stok)
        """), {"kode": kode, "nama": nama, "kategori": kategori,
               "supplier": supplier, "harga": harga, "stok": stok})
        conn.commit()

def tambah_stok_sp(kode, jumlah):
    with engine.connect() as conn:
        conn.execute(text("CALL sp_tambah_stok(:kode, :jumlah)"),
                     {"kode": kode, "jumlah": jumlah})
        conn.commit()

def get_harga_produk(kode):
    with engine.connect() as conn:
        res = conn.execute(text("""
            SELECT fn_get_harga(:kode) AS harga
        """), {"kode": kode}).fetchone()
        return res.harga

def lihat_view_transaksi():
    with engine.connect() as conn:
        res = conn.execute(text("SELECT * FROM v_transaksi_detail"))
        return res.fetchall()