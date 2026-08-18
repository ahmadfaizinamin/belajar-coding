package latihan;

import java.text.DecimalFormat;
import java.util.Scanner;

public class comp {
     public static void main (String[] args) {
        Scanner input = new Scanner(System.in);

        DecimalFormat mata_uang = new DecimalFormat("Rp #,##0.00");

        String nama_barang, pilih;
        int harga_barang, jumlah_barang,total;
        double pajak, bayar;

        System.out.print(
            "===> Aura Komputer <===" +
            "\n1. Mainboard\t: Rp1.500.000" +
            "\n2. Harddisk\t: Rp800.000" +
            "\n3. Prossesor\t: Rp2.500.000" +
            "\n4. Windows\t: Rp900.000" +
            "\n5. Office 365\t: Rp750.000" +
            "\nMau beli apa? : ");

        pilih = input.nextLine();

        nama_barang = (pilih.equalsIgnoreCase("Mainboard") || pilih.equals("1"))? "Mainboard"
                    : (pilih.equalsIgnoreCase("Harddisk") || pilih.equals("2"))? "Harddisk"
                    : (pilih.equalsIgnoreCase("Prossesor") || pilih.equals("3"))? "Prossesor"
                    : (pilih.equalsIgnoreCase("Windows") || pilih.equals("4"))? "Windows"
                    : (pilih.equalsIgnoreCase("Office 365") || pilih.equals("5"))? "Office 365"
                    : "";

        harga_barang = (nama_barang.equals("Mainboard"))? 1500000
                    : (nama_barang.equals("Harddisk"))? 800000
                    : (nama_barang.equals("Prossesor"))? 2500000
                    : (nama_barang.equals("Windows"))? 900000
                    : (nama_barang.equals("Office 365"))? 750000
                    : 0;

    System.out.print("Masukkan jumlah barang: ");
    jumlah_barang = input.nextInt();

    total = harga_barang * jumlah_barang;

    pajak = (total >= 1000000)? (total * 0.15)
          : 0;

    bayar = total + pajak;

    System.out.print("\n\n");

    System.out.println("===> Nota Aura Komputer <===" +
        "\nNama Barang\t\t: " + nama_barang + "@" + jumlah_barang +
        "\nHarga Barang\t: " + mata_uang.format(harga_barang) +
        "\nTotal Harga\t\t: " + mata_uang.format(total) +
        "\nPajak Barang\t:" + mata_uang.format(pajak) +
        "\nHarga Barang\t: " + mata_uang.format(bayar)
    
    );
    
}
}
