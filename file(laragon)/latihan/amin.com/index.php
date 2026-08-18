<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BELAJAR</title>
</head>

<body>
    <form action="simpan.php" method="post">
        <label>Nama: </label><br>
        <input type="text" name="nama" required>
        <br><br>
        <label>Pesan: </label><br>
        <textarea name="pesan" required></textarea>
        <br><br>
        <button type="submit" name="kirim">kirim</button>
    </form>
</body>

</html>