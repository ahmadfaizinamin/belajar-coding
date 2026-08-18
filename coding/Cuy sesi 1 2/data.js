// NAMA

const namaku = document.getElementById("namaku");

let namaSaya = "lengkap"

function generateNama() {
    let nama;

    if (namaSaya == "lengkap") {
        nama = "Ahmad Faizin Amin"
    }

    else if (namaSaya == "panggilan") {
        nama = "Amin"
    }

    return namaku.innerHTML = "Nama saya adalah " + nama;
}

// USIA

const usiaku = document.getElementById("usiaku");

let lahir = 2009;

function generateUsia() {

    let usia;

    if (lahir = 2009) {
        usia = 16
    }

    else {
        usia = "tidak tahu"
    }

    return usiaku.innerHTML = "Usia saya " + usia
}

// GENERASI

const gen = document.getElementById("generasi");

let usia = 16;

function generateGenerasi() {
    let generasi;

    if (usia >= 12 && usia < 20) {
        generasi = "generasi remaja"
    }

    else if (usia >= 20 && usia < 30) {
        generasi = "generasi muda"
    }
    else if (usia >= 30 && usia < 50) {
        generasi = "generasi dewasa"
    }
    else if (usia >= 50) {
        generasi = "generasi tua"
    }
    else {
        generasi = "generasi bayi"
    }

    return gen.innerHTML = generasi;
}

// GENERATE

generateNama();
generateUsia();
generateGenerasi();