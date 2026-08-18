username_benar = "admin"
password_benar = "admin123"

percobaan = 0 
maxpercobaan = 3

while percobaan < maxpercobaan:
    print("\n=== Login Sederhana ===")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")
    
    if username == username_benar and password == password_benar:
        print(f"\nLogin berhasil! Selamat datang {username}")
        break
    else:
        print("\n!!! Login gagal !!! \nUsername atau Password salah!")
        percobaan += 1
        print(f"Percobaan tersisa {maxpercobaan - percobaan}")

if percobaan == maxpercobaan:
    print("\nAkses ditolak!! \nMohon coba lagi besok!!")