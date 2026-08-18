<?php 
include 'koneksi.php';
?>

<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dasboard</title>
</head>
<body>
    <h1>Daftar user</h1>

    <table border="1" cellpadding="10" cellspacing="0">
        <tr>
            <th>No</th>
            <th>Username</th>
            <th>Aksi</th>
        </tr>

        <?php 
            $query = "SELECT * FROM users";
            $hasil = mysqli_query($conn, $query);

            while ($baris = mysqli_fetch_assoc($hasil)) {
                echo "<tr>";
                echo "<td>" . $baris['id'] . "</td>";
                echo "<td>" . $baris['username'] . "</td>";
                echo "<td> 
                        <a href='edit.php?id=" . $baris['id'] . "'>Edit</a>

                        <a href='hapus.php?id=" . $baris['id'] . "' onclick='return confirm(\"Mau hapus kah bos?\")'>Hapus</a>
                    </td>";
                echo "</tr>";
            }
        ?>
    </table>

    <br>
    <a href="register.php">Tambah akun baru</a>
</body>
</html>