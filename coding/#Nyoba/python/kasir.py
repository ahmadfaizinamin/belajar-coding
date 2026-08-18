# DAFTAR BARANG 
daftar_barang = {
    "gas": 15000,
    "minyak": 8000,
    "sabun": 3000,
    "sampo": 3000,
    "beras": 20000,
    "sikat gigi": 5000
}

print("<=====[ WARUNG BAROKAH ]=====>")
for barang, harga in daftar_barang.items():
    print(f"{barang} : {harga:,}".replace(",","."))
    
# INPUT & PROSES 
total_bayar = 0

while True:
    
    barang = input("\nMau beli apa kak?: ").lower()
    if barang in daftar_barang:
        while True:
            try:
                jumlah = int(input("Beli berapa kak?: "))
                break
            except ValueError:
                print("Jumlah harus beerupa angka!!")
        harga_satuan = daftar_barang[barang]
        total_bayar += harga_satuan * jumlah
    else:
        print(f"Maaf kak, barang {barang} sedang kosong")
        
    tambah = input("Ada lagi kak? [y/t]: ").lower()
    if tambah == "t":
        break
    
print(f"Total bayar : Rp{total_bayar}")