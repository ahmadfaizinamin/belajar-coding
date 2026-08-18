<?php 

include("koneksi.php");

// cek apakah tomblo simpan sudak diklik
if (isset($_POST["simpan"])) {

    // ambil data dari formulir
    $id = $_POST["id"];
    $nama = $_POST["nama"];
    $email = $_POST["email"];
    $telepon = $_POST["telepon"];
    $jk = $_POST["kelamin"];

    // buat query update
    $sql = "UPDATE tb_siswa SET nama='$nama', email='$email', telepon='$telepon', kelamin='$jk' WHERE id=$id";
    $query = mysqli_query($conn, $sql);

    // apakah query update berhasil
    if ($query) {
        // berhasil >>> alihkan ke list-siswa.php
        header("Location: list-siswa.php");
    } else {
        // gagal >>> tampilkan pesan
        die("Gagal menyimpan perubahan...");
    }

} else {
    die("Akses dilarang...");
}