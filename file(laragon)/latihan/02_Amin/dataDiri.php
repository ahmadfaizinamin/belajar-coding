<?php
$nama = $_POST["nama"];
$tmpLahir = $_POST["tmpLahir"];
$tglLahir = $_POST["tglLahir"];
$agama = $_POST["agama"];
$kelamin = $_POST["kelamin"];
$alamat = $_POST["alamat"];
$no = $_POST["no"];
$jurusan = $_POST["jurusan"];
$suku = $_POST["suku"];
$warganegara= $_POST["warganegara"];
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FORM DATA DIRI</title>
</head>
<body>
    <h1>FORMULIR ISIAN DATA</h1>

    <P>Terima kasih <?php echo $nama ?>, berikut adalah data diri anda: </P>

    <ol>
        <li>Nama Lengkap: <?php echo $nama; ?></li>
        <li>Tempat Lahir: <?php echo $tmpLahir; ?></li>
        <li>Tanggal Lahir: <?php echo $tglLahir; ?></li>
        <li>Agama: <?php echo $agama; ?></li>
        <li>Jenis Kelamin: <?php echo $kelamin; ?></li>
        <li>Alamat Rumah: <?php echo $alamat; ?></li>
        <li>No. HP: <?php echo $no; ?></li>
        <li>Kompetensi Keahlian: <?php echo $jurusan; ?></li>
        <li>Suku: <?php echo $suku; ?></li>
        <li>Kewarganegaraan: <?php echo $warganegara; ?></li>
    </ol>
</body>
</html>