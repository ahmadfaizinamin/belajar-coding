<?php
include 'koneksi.php';

$id = $_GET['id'];

$query_ambil = "SELECT * FROM users WHERE id = '$id'";
$hasil_ambil = mysqli_query($conn, $query_ambil);
$baris = mysqli_fetch_assoc($hasil_ambil);

if (isset($_POST['simpan'])) {
    $username_baru = $_POST['username'];
    $password_baru = $_POST['password'];


}

?>

<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <h1>Edit User</h1>

    <form action="" method="post">
        <label for="">Username:</label>
        <br>
        
    </form>
</body>
</html>