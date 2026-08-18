<?php
include 'koneksi.php';

if (isset($_POST['daftar'])) {
    $username = $_POST['username'];
    $password = $_POST['password'];

    $password_acak = password_hash($password, PASSWORD_DEFAULT);

    $query = "INSERT INTO users (username, password) VALUE ('$username', '$password_acak')";

    $hasil = mysqli_query($conn, $query);

    if ($hasil) {
        echo ("<script>alert('Alhamdulillah, akun berhasil dibuat!');</script>");
    } else {
        echo ("<script>alert('Yahh gagal bro: " . mysqli_error($conn) . "');</script>");
    }
}
?>

<!DOCTYPE html>
<html lang="id">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Halaman Register</title>
</head>

<body>
    <h1>Buat Akun Baru</h1>

    <form action="" method="post">
        <label>Username</label><br>
        <input type="text" name="username" required><br><br>

        <label>Password</label><br>
        <input type="password" name="password" required><br><br>

        <button type="submit" name="daftar">Daftar</button>
    </form>

    <br>
    <p>Sudah punya akun? <a href="login.php">Login di sini</a></p>
</body>

</html>