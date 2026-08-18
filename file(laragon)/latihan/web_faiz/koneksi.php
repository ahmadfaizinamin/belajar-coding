<?php

$host = "localhost";
$usn = "root";
$pw = "";
$db = "belajar_login";

$conn = mysqli_connect($host, $usn, $pw, $db);

if (!$conn) {
    die("gakbisa bro: " . mysqli_connect_error());
} else {
    // echo("bisa bro, lanjut aja.");
}