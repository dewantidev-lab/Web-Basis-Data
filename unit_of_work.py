from sqlalchemy import create_engine, text
from config import DATABASE_URL

engine = create_engine(DATABASE_URL, echo=False, future=True)

class UnitOfWork:
    def __enter__(self):
        self.conn = engine.connect()
        self.tx = self.conn.begin()
        return self.conn

    def __exit__(self, exc_type, exc, tb):
        if exc:
            print("ERROR - rollback transaksi")
            self.tx.rollback()
        else:
            self.tx.commit()
        self.conn.close()

# Fungsi transaksi harus berada DI LUAR class UnitOfWork
def transaksi_penjualan(no_trans, tgl, id_pelanggan, id_pegawai,
                        kode_produk, jumlah, id_bayar, metode):
    with UnitOfWork() as conn:

        # 1. Cek stok produk
        row = conn.execute(text("""
            SELECT stok FROM produk WHERE kode_produk=:kp FOR UPDATE
        """), {"kp": kode_produk}).fetchone()

        if not row:
            raise ValueError("Produk tidak ditemukan!")

        stok = row.stok

        if stok < jumlah:
            raise ValueError("Stok tidak cukup!")

        # 2. Insert transaksi
        conn.execute(text("""
            INSERT INTO transaksi VALUES (:no, :tgl, :pel, :peg, 0)
        """), {
            "no": no_trans,
            "tgl": tgl,
            "pel": id_pelanggan,
            "peg": id_pegawai
        })

        # 3. Ambil harga produk
        harga_produk = conn.execute(text("""
            SELECT harga FROM produk WHERE kode_produk=:kp
        """), {"kp": kode_produk}).fetchone().harga

        subtotal = harga_produk * jumlah

        # 4. Insert detail (TRIGGER jalan di sini)
        conn.execute(text("""
            INSERT INTO detail_transaksi VALUES (:no, :kp, :jumlah, :sub)
        """), {
            "no": no_trans,
            "kp": kode_produk,
            "jumlah": jumlah,
            "sub": subtotal
        })

        # 5. Update total harga transaksi
        conn.execute(text("""
            UPDATE transaksi SET total_harga=:total WHERE no_transaksi=:no
        """), {
            "total": subtotal,
            "no": no_trans
        })

        # 6. Insert pembayaran
        conn.execute(text("""
            INSERT INTO pembayaran VALUES (:idb, :no, :metode, :bayar, 'LUNAS')
        """), {
            "idb": id_bayar,
            "no": no_trans,
            "metode": metode,
            "bayar": subtotal
        })