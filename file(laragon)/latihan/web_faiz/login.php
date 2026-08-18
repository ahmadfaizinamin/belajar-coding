<?php
include 'koneksi.php';

if (isset($_POST['login'])) {
    $username = $_POST['username'];
    $password = $_POST['password'];

    $query = "SELECT * FROM users WHERE username = '$username'";
    $hasil = mysqli_query($conn, $query);

    if (mysqli_num_rows($hasil) === 1) {
        $baris = mysqli_fetch_assoc($hasil);

        if (password_verify($password, $baris['password'])) {
            echo "<script>alert('Login berhasil bro!');</script>";
        } else {
            echo "<script>alert('Password salah bos!');</script>";
        }
    } else {
        echo "<script>alert('Username gk ada mas');</script>";
    }
}
?>

<!DOCTYPE html>
<html lang="id">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Halaman Login</title>
</head>

<body>
    <h1>Login akun</h1>

    <form action="" method="post">
        <label>Username</label><br>
        <input type="text" name="username" required><br><br>

        <label>Password</label><br>
        <input type="password" name="password" required><br><br>

        <button type="submit" name="login">Login</button>
    </form>

    <br>
    <p>Belum punya akun? <a href="register.php">Daftar di sini</a></p>
</body>

</html>