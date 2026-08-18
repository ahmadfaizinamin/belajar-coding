# ==== K A S I R  T O K O  S E M B A K O ====

# LOGIN

username_benar = "admin"
password_benar = "admin123"

percobaan = 0

while percobaan < 3:
    print("\n=====================")
    print("=== HALAMAN LOGIN ===")
    print("=====================\n")

    while True:
        username = input("Masukkan username: ")
        if username == "":
            print("\nUsername tidak boleh kosong !!\n")
        else:
            password = input("Masukkan password: ")
            break

    if username == username_benar and password == password_benar:
        print(f"\n✅ Login berhasil, selamat datang {username}")
        print("=====================\n")
        break
    else:
        print("\n❌ Login gagal \nUsername atau Password salah")
        percobaan += 1

if percobaan == 3:
    print("Anda sudah 3x gagal \nCoba lagi besok\n")
    exit()

# KASIR

daftar_barang = {
    "beras": 30000,
    "minyak": 15000,
    "gula": 10000,
    "garam": 8000,
    "tepung": 8000,
    "telur": 2500,
    "indomie": 3000,
    "kopi": 3000,
    "teh": 2000,
}

total_bayar = 0
keranjang_belanja = {}


def menu():
    print("\n=== KASIR ADMIN SEMBAKO ===")
    print("1. Pilih barang")
    print("2. Lihat keranjang")
    print("3. Bayar belanja")
    print("4. Hapus barang")
    print("5. Keluar\n")


def pilih():
    global total_bayar

    while True:
        print("\n=== DAFTAR BARANG ===")
        for brg, hrg in daftar_barang.items():
            print(f"{brg} : Rp{hrg:,}".replace(",", "."))
        print("=====================")

        barang = input("\nMasukkan nama barang: ").strip().lower()
        if barang == "":
            print("\nNama barang tidak boleh kosong !!")
            continue
        
        if barang in daftar_barang:
            while True:
                try:
                    jumlah = int(input("\nMasukkan jumlah barang: "))
                    if jumlah <= 0:
                        print("\nJumlah harus lebih dari 0!!")
                    else:
                        if barang in keranjang_belanja:
                            keranjang_belanja[barang] += jumlah
                        else:
                            keranjang_belanja[barang] = jumlah

                        harga_satuan = daftar_barang[barang]
                        total_bayar += harga_satuan * jumlah
                        break
                except ValueError:
                    print("\nJumlah harus berupa angka!!")
        else:
            print(f"\nMaaf, barang {barang} sedang kosong")
            continue

        while True:
            tambah = input("\nAda lagi? [y/t]: ").strip().lower()
            if tambah == "t":
                print("\nSemua barang telah dimasukkan ke keranjang")
                tidak_tambah = True
                break
            elif tambah == "y":
                tidak_tambah = False
                break
            else:
                print("\nInput harus berupa [y/t] !!")
        if tidak_tambah:
            break


def keranjang():
    if not keranjang_belanja:
        print("\nKeranjang anda masih kosong !!")
        return
    
    print("\n=====================")
    print("===== KERANJANG =====")
    print("=====================")
    for brng, jmlh in keranjang_belanja.items():
        print(f"{brng} x {jmlh} : Rp{daftar_barang[brng] * jmlh:,}".replace(",", "."))
    print(f"\nTotal bayar : Rp{total_bayar:,}".replace(",", "."))
    print("=====================\n")


def hapus():
    global total_bayar

    while True:
        if not keranjang_belanja:
            print("\nKeranjang anda masih kosong!!")
            return
        print("\n======================")
        print("==== HAPUS BARANG ====")
        print("======================")
        for brng, jmlh in keranjang_belanja.items():
            print(
                f"{brng} x {jmlh} : Rp{daftar_barang[brng] * jmlh:,}".replace(",", ".")
            )
        print("======================\n")

        brg_hapus = input("Masukkan nama barang: ").strip().lower()
        if brg_hapus in keranjang_belanja:
            while True:
                try:
                    jmlh_hapus = int(input("\nMasukkan jumlah yang dihapus: "))

                    if jmlh_hapus > keranjang_belanja[brg_hapus]:
                        print(f"\nBarang {brg_hapus}mu hanya ada {keranjang_belanja[brg_hapus]} biji!!")
                    else:
                        hrg_hapus = daftar_barang[brg_hapus]
                        keranjang_belanja[brg_hapus] -= jmlh_hapus
                        total_bayar -= hrg_hapus * jmlh_hapus
                        
                        if keranjang_belanja[brg_hapus] == 0:
                            del keranjang_belanja[brg_hapus]
                            print(f"\nSemua barang {brg_hapus} telah dihapus dari keranjang!!")
                            break
                        else:
                            print(f"\n{jmlh_hapus} biji {brg_hapus} telah dihapus dari keranjang!!")
                            break
                except ValueError:
                    print("\nJumlah harus berupa angka!!")
        else:
            print(f"\nBarang {brg_hapus} tidak ada dalam keranjang")
            continue
            
        while True:
            hps_lagi = input("\nIngin hapus lagi [y/t]: ").strip().lower()
            
            if hps_lagi == "t":
                keluar_hps = True
                break
            elif hps_lagi =="y":
                keluar_hps = False
                break
            else:
                print("\nInput harus berupa [y/t] !!")
        if keluar_hps:
            break


def bayar():
    global keranjang_belanja, total_bayar
    
    if not keranjang_belanja:
        print("\nKeranjang anda masih kosong!! Tidak bisa melakukan pembayaran !!")
        return

    while True:
        print("\n======================")
        print("===== PEMBAYARAN =====")
        print("======================")
        for brng, jmlh in keranjang_belanja.items():
            print(f"{brng} x {jmlh} : Rp{daftar_barang[brng] * jmlh:,}".replace(",", "."))
        print(f"\nTotal bayar : Rp{total_bayar:,}".replace(",", "."))
        print("======================")
        try:
            uang = int(input("\nMasukkan nominal bayar: "))
            if uang <= 0:
                print("\nNominal harus lebih dari 0!!")
            elif uang < total_bayar:
                kurang = total_bayar - uang
                print(f"\nMaaf uang anda kurang Rp{kurang:,}".replace(",", "."))
            else:
                kembalian = uang - total_bayar

                print("\n=== TOKO ADMIN SEMBAKO ===")
                for brng, jmlh in keranjang_belanja.items():
                    print(
                        f"{brng} x {jmlh} : Rp{daftar_barang[brng] * jmlh:,}".replace(",", "."))
                print(f"\nTotal bayar     : Rp{total_bayar:,}".replace(",", "."))
                print(f"Total uang      : Rp{uang:,}".replace(",", "."))
                print(f"Total kembalian : Rp{kembalian:,}".replace(",", "."))
                print("==========================")
                print("====== TERIMA KASIH ======")
                print("==========================")

                keranjang_belanja.clear()
                total_bayar = 0
                break
        except ValueError:
            print("\nNominal harus berupa angka!!")
            
def keluar():
    while True:
        yakin = input("\nApakah anda yakin [y/t]: ")
        
        if yakin == "y":
            print("\nKeluar dari program, Terima kasih!\n")
            exit()
        elif yakin == "t":
            break
        else:
            print("\nInput harus berupa [y/t] !!")
            continue


def main():
    while True:
        menu()
        try:
            pilihan = int(input("Mau apa [1/2/3/4/5]: "))
            if pilihan == 1:
                pilih()
            elif pilihan == 2:
                keranjang()
            elif pilihan == 3:
                bayar()
            elif pilihan == 4:
                hapus()
            elif pilihan == 5:
                keluar()
            else:
                print("\nPilihan harus berupa [1/2/3/4/5] !")
        except ValueError:
            print("Pilihan harus berupa angka!")


if __name__ == "__main__":
    main()
