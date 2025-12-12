from dal import *
from unit_of_work import transaksi_penjualan

def menu():
    while True:
        print("\n=== FASHION STORE CONSOLE APP ===")
        print("1. Tambah Pelanggan")
        print("2. Lihat Pelanggan")
        print("3. Tambah Stok (Stored Procedure)")
        print("4. Cek Harga Produk (Function)")
        print("5. Lihat View Transaksi")
        print("6. Transaksi Penjualan (Unit of Work)")
        print("0. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            idp = input("ID: ")
            nama = input("Nama: ")
            telp = input("Telp: ")
            almt = input("Alamat: ")
            tambah_pelanggan(idp, nama, telp, almt)

        elif pilih == "2":
            for row in tampil_pelanggan():
                print(row)

        elif pilih == "3":
            kode = input("Kode Produk: ")
            jumlah = int(input("Tambah berapa?: "))
            tambah_stok_sp(kode, jumlah)

        elif pilih == "4":
            kode = input("Kode Produk: ")
            print("Harga:", get_harga_produk(kode))

        elif pilih == "5":
            for row in lihat_view_transaksi():
                print(row)

        elif pilih == "6":
            no = input("No Transaksi: ")
            tgl = input("Tanggal (YYYY-MM-DD): ")
            pel = input("ID Pelanggan: ")
            peg = input("ID Pegawai: ")
            kp = input("Kode Produk: ")
            jml = int(input("Jumlah: "))
            idb = input("ID Pembayaran: ")
            metode = input("Metode Bayar: ")

            transaksi_penjualan(no, tgl, pel, peg, kp, jml, idb, metode)

        elif pilih == "0":
            break


if __name__ == "__main__":
    menu()