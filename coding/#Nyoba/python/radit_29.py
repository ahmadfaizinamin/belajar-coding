print("=== Kalkulator Biasa ===")

while True:

    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))
    operator = input("Pilih operator (+, -, *, /): ")

    if operator == "+":
        hasil = angka1 + angka2
    elif operator == "-":
        hasil = angka1 - angka2
    elif operator == "*":
        hasil = angka1 * angka2
    elif operator == "/":
        hasil = angka1 / angka2
    else:
        print("Operator tidak dikenali.")
        continue

    print(f"Hasil: {hasil}")

    lanjut = input("Hitung lagi? (y/t): ")
    if lanjut == "y":
        continue
    else:
        print("Terimakasih sudah mencoba!!")
        break