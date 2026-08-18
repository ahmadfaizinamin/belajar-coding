<?php

include("koneksi.php");

// cek apakah tombol daftar sudah diklik atau belum
if (isset($_POST["daftar"])) {
    
    // ambil data dari formulir
    $nama = htmlspecialchars($_POST["nama"]);
    $email = htmlspecialchars($_POST["email"]);
    $telepon = htmlspecialchars($_POST["telepon"]);
    $kelamin = htmlspecialchars($_POST["kelamin"]);

    // buat query
    $sql = "INSERT INTO tb_siswa (nama, email, telepon, kelamin) VALUE ('$nama', '$email', '$telepon', '$kelamin')";
    $query = mysqli_query($conn, $sql);

    // apakah query simpan behasil
    if ($query) {
        // kalau berhasil alihkan ke index.php dengan status=sukses
        header("Location: index.php?status=sukses");
    } else {
        // kalau gagal alihkan ke index.php dengan status=gagal
        header("Location: index.php?status=gagal");
    }

} else {
    die("Akses dilarang...");
}