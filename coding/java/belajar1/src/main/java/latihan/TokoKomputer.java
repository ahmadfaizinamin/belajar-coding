/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package latihan;
import java.util.Scanner;
import java.text.DecimalFormat;
/**
 *
 * @author Ahmad FA
 */
public class TokoKomputer {
    public static void main(String[] args){
        Scanner input = new Scanner(System.in);
        //format mata uang
        DecimalFormat mata_uang = new DecimalFormat("Rp#,##0.00");
        
        //variabel
        String brg, pilih;
        int hrg_brg, jml_brg, total;
        double pajak, bayar;
        
        //menu
        System.out.print("""
                         === Toko Komputer ===
                         1. Mainboard\t: Rp1.500.000
                         2. Hardisk\t: Rp800.000
                         3. Prosesor\t: Rp2.500.000
                         4. Windows\t: Rp900.000
                         5. Office 365\t: Rp750.000
                         Pilih barang : """);
        pilih = input.nextLine();
        
        //barang dipilih
        brg = (pilih.equalsIgnoreCase("Mainboard")) || (pilih.equals("1"))? "Mainboard"
                :(pilih.equalsIgnoreCase("Hardisk")) || (pilih.equals("2"))? "Hardisk"
                :(pilih.equalsIgnoreCase("Prosesor")) || (pilih.equals("3"))? "Prosesor"
                :(pilih.equalsIgnoreCase("Windows")) || (pilih.equals("4"))? "Windows"
                :(pilih.equalsIgnoreCase("Office 365")) || (pilih.equals("5"))? "Office 365"
                :"";
        
        //harga barang
        hrg_brg = (brg.equalsIgnoreCase("Mainboard"))? 1500000
                :(brg.equalsIgnoreCase("Hardisk"))? 800000
                :(brg.equalsIgnoreCase("Prosesor"))? 2500000
                :(brg.equalsIgnoreCase("Windows"))? 600000
                :(brg.equalsIgnoreCase("Office 365"))? 750000
                :0;
        
        //jumlah barang
        System.out.print("Jumlah barang : ");
        jml_brg = input.nextInt();
        
        //hitung total
        total = hrg_brg * jml_brg;
        
        //hitung pajak >= 1jt 15%
        pajak = (total >= 1000000)? total * 0.15
                :0;
        
        //harga bayar
        bayar = total + pajak;
        
        //output
        System.out.println("Nama Barang\t: " + brg + " @" + jml_brg);
        System.out.println("Harga Barang\t: " + mata_uang.format(hrg_brg));
        System.out.println("Total Harga\t: " + mata_uang.format(total));
        System.out.println("Pajak Barang\t: " + mata_uang.format(pajak));
        System.out.println("Harga bayar\t: " + mata_uang.format(bayar));
    }
}
