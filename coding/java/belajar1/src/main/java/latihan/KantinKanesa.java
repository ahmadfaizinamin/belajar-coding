/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package latihan;
import java.util.Scanner;
/**
 *
 * @author Ahmad FA
 */
public class KantinKanesa {
    public static void main(String[] args){
        Scanner input = new Scanner(System.in);
        //variabel
        int ktgr, sub_ktgr, harga, jml_pesan, total;
        double diskon;
        String menu;
        
        //kategori
        System.out.print("=== Kategori ==="
                + "\n1. Makanan"
                + "\n2. Minuman"
                + "\nPilih kategori : ");
        ktgr = input.nextInt();
        
        //menu & sub kategori
        System.out.println((ktgr == 1)? "\n=== Makanan ==="
                + "\n1. Ayam Geprek\t: 7k"
                + "\n2. Ayam Katsu\t: 8k"
                + "\n3. Ayam Celup\t: 9k"
                + "\n4. Mie Jebew\t: 10k"
                : (ktgr == 2)? "\n=== Minuman ==="
                + "\n1. Air Mineral\t: 3k"
                + "\n2. Es teh\t: 5k"
                + "\n3. Pop Es\t: 6k"
                + "\n4. Susu Uht\t: 7k"
                : "INPUT TIDAK VALID!!");
        System.out.print("Pilih menu : ");
        sub_ktgr = input.nextInt();
        
        menu = (ktgr == 1 && sub_ktgr == 1)? "Ayam Geprek"
                :(ktgr == 1 && sub_ktgr == 2)? "Ayam Katsu"
                :(ktgr == 1 && sub_ktgr == 3)? "Ayam Celup"
                :(ktgr == 1 && sub_ktgr == 4)? "Mie Jebew"
                :(ktgr == 2 && sub_ktgr == 1)? "Air Mineral"
                :(ktgr == 2 && sub_ktgr == 2)? "Es Teh"
                :(ktgr == 2 && sub_ktgr == 3)? "Pop Es"
                :(ktgr == 2 && sub_ktgr == 4)? "Susu Uht"
                :"TIDAK VALID!";
                
        //harga
        harga = (ktgr == 1 && sub_ktgr == 1)? 7000
                :(ktgr == 1 && sub_ktgr == 2)? 8000
                :(ktgr == 1 && sub_ktgr == 3)? 9000
                :(ktgr == 1 && sub_ktgr == 4)? 10000
                :(ktgr == 2 && sub_ktgr == 1)? 3000
                :(ktgr == 2 && sub_ktgr == 2)? 5000
                :(ktgr == 2 && sub_ktgr == 3)? 6000
                :(ktgr == 2 && sub_ktgr == 4)? 7000
                :0;
        
        //jumlah
        System.out.print("Jumlah pesanan : ");
        jml_pesan = input.nextInt();
        
        //total harga
        total = harga * jml_pesan;
        
        //diskon >= 50k 10%
        diskon = (total >= 50000)? total * 0.1
                :0;
        
        //nota
        System.out.println(
            (total >= 50000)?
                "\n=== Nota Pembayaran ==="
                +"\nMenu\t: " + menu + " Rp" + harga + " @" + jml_pesan
                +"\nTotal Harga\t: Rp" + total
                +"\nDiskon\t: Rp" + diskon
                +"\nTotal Akhir\t: Rp" + (total-diskon)
            : 
                "\n=== Nota Pembayaran ==="
                +"\nMenu\t: " + menu + " Rp" + harga + " @" + jml_pesan
                +"\nTotal Harga\t: Rp" + total
        );
    }
}
