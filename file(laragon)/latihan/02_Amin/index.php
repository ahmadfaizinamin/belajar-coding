<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FORM DATA DIRI</title>
</head>
<body>
    <h1>FORMULIR ISIAN DATA</h1>

    <form action="dataDiri.php" method="post">
        <label>Nama Lengkap: </label><br>
        <input type="text" name="nama" required>
        <br><br>
        <label>Tempat Lahir: </label><br>
        <input type="text" name="tmpLahir" required>
        <br><br>
        <label>Tanggal Lahir: </label><br>
        <input type="date" name="tglLahir" required>
        <br><br>
        <label>Agama: </label><br>
        <input type="text" name="agama" required>
        <br><br>
        <label>Jenis Kelamin: </label><br>
        <label><input type="radio" name="kelamin" value="Laki-Laki">Laki-Laki</label>
        <label><input type="radio" name="kelamin" value="Perempuan">Perempuan</label>
        <br><br>
        <label>Alamat Rumah: </label><br>
        <textarea name="alamat" required></textarea>
        <br><br>
        <label>No. HP: </label><br>
        <input type="text" name="no" required>
        <br><br>
        <label>Kompetensi Keahlian: </label><br>
        <input type="text" name="jurusan" required>
        <br><br>
        <label>Suku: </label><br>
        <input type="text" name="suku" required>
        <br><br>
        <label>Kewarganegaraan: </label><br>
        <input type="text" name="warganegara" required>
        <br><br>
        <button type="submit">Kirim</button>
    </form>
</body>
</html>