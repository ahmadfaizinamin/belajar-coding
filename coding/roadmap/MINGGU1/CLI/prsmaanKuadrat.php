<?php
function rumusAljabar(int $x1, int $x2)
{
    if ($x1 <= 0 || $x2 <= 0) {
        throw new Exception("Angka tidak boleh kurang dari 1\n");
    }

    $jumlah = $x1 + $x2;
    $kali = $x1 * $x2;

    echo "Persamaan kuadrat: x^2 - " . $jumlah . "x + " . $kali . " = 0\n";
}

echo "\n=== Menghitung Persamaan Kuadrat ===\n";
echo "Masukkan angka X1: ";
$angka1 = trim(fgets(STDIN));
echo "Masukkan angka X2: ";
$angka2 = trim(fgets(STDIN));

try {
    $x1 = (int)$angka1;
    $x2 = (int)$angka2;

    rumusAljabar($x1, $x2);
} catch (Exception $e) {
    echo "ERROR bang: " . $e->getMessage() . "\n";
}