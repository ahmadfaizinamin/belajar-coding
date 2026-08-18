harga_per_jam = 15000
harga_sewa_pulang = 50000

def tampilkan_menu():
    print("\n===== Kasir Rental PS 4 =====")
    print("1. Sewa per Jam                  - Rp 15.000")
    print("2. Sewa Untuk Dibawa Pulang      - Rp 50.000")
    print("3. Keluar")

def sewa_ps():
    while True:
        try:
            jam_sewa = int(input("Masukkan jumlah jam sewa: "))
            if jam_sewa < 1:
                print("Jam sewa harus lebih besar dari 0!")
                continue
            total_biaya = jam_sewa * harga_per_jam
            print(f"\nTotal biaya sewa untuk {jam_sewa} jam adalah: Rp {total_biaya}")
            break
        except ValueError:
            print("Input tidak valid! Mohon masukkan angka untuk jumlah jam.")

    while True:
        try:
            pembayaran = int(input("\nMasukkan uang yang dibayar: Rp "))
            if pembayaran < total_biaya:
                print(f"Uang yang dibayar kurang.")
            else:
                kembalian = pembayaran - total_biaya
                print(f"Pembayaran berhasil. Kembalian: Rp {kembalian}")
                break
        except ValueError:
            print("Input tidak valid! Mohon masukkan angka untuk uang yang dibayar.")

    if pembayaran >= total_biaya:
        kembalian = pembayaran - total_biaya
        print("\n=== STRUK PEMBAYARAN ===")
        print(f"Total Bayar : Rp{total_biaya:,.0f}")
        print(f"Uang Tunai  : Rp{pembayaran:,.0f}")
        print(f"Kembalian   : Rp{kembalian:,.0f}")
        print("=========================")

    pilihan_lanjut = input("\nApakah Anda ingin melanjutkan transaksi? (ya/tidak): ").strip().lower()
    if pilihan_lanjut != 'ya':
        print("\nTerima kasih telah menggunakan layanan kami!")
        exit()

def harian():
    while True:
        try:
            jam_sewa = int(input("Masukkan jumlah harian sewa: "))
            if jam_sewa < 1:
                print("Jam sewa harus lebih besar dari 0!")
            else:
                total_biaya = jam_sewa * harga_sewa_pulang
                print(f"\nTotal biaya sewa untuk {jam_sewa} hari adalah: Rp {total_biaya}")
                break
        except ValueError:
            print("Input tidak valid! Mohon masukkan angka untuk jumlah jam.")

    while True:
        try:
            pembayaran = int(input("\nMasukkan uang yang dibayar: Rp "))
            if pembayaran < total_biaya:
                print(f"Uang yang dibayar kurang.")
            else:
                kembalian = pembayaran - total_biaya
                print(f"Pembayaran berhasil. Kembalian: Rp {kembalian}")
                break
        except ValueError:
            print("Input tidak valid! Mohon masukkan angka untuk uang yang dibayar.")

    if pembayaran >= total_biaya:
        kembalian = pembayaran - total_biaya
        print("\n=== STRUK PEMBAYARAN ===")
        print(f"Total Bayar : Rp{total_biaya:,.0f}")
        print(f"Uang Tunai  : Rp{pembayaran:,.0f}")
        print(f"Kembalian   : Rp{kembalian:,.0f}")
        print("=========================")

    pilihan_lanjut = input("\nApakah Anda ingin melanjutkan transaksi? (ya/tidak): ").strip().lower()
    if pilihan_lanjut != 'ya':
        print("\nTerima kasih telah menggunakan layanan kami!")
        exit()

def main():
    while True:
        tampilkan_menu()
        try:
            pilihan = int(input("\nPilih menu (1/2/3): "))
            if pilihan == 1:
                sewa_ps()
            elif pilihan == 2:
                harian()
            elif pilihan == 3:
                print("\nTerima kasih telah menggunakan layanan kami!")
                break
            else:
                print("Pilihan tidak valid! Silakan pilih 1,2 atau 3.")
        except ValueError:
            print("Input tidak valid! Mohon pilih angka 1,2 atau 3.")

if __name__ == "__main__":
    main()
