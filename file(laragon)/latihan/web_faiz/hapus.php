<?php
include 'koneksi.php';

$id = $_GET['id'];

$query = "DELETE FROM users WHERE id = '$id'";
$hasil = mysqli_query($conn, $query);

if ($hasil) {
    echo "<script>
        alert('Data berhasil dihapus bos!');
        window.location.href = 'dasboard.php';
    </script>";
}else {
    echo "<script>
        alert('Gakbisa hapus bro!: ' . mysqli.error($conn));
    </script>";
}