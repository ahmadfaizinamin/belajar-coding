function kontrol() {
    // lampu ruangan keluarga
    let lampu_klrg1 = document.getElementById("lamp_klrg1");
    let lampu_klrg2 = document.getElementById("lamp_klrg2");
    let lampu_klrg3 = document.getElementById("lamp_klrg3");
    // lampu ruangan makan
    let lampu_makan1 = document.getElementById("lamp_makan1");
    // lampu ruangan tidur
    let lampu_tidur1 = document.getElementById("lamp_tidur1");
    let lampu_tidur2 = document.getElementById("lamp_tidur2");
    // lampu ruangan tamu
    let lampu_tamu1 = document.getElementById("lamp_tamu1");
    let lampu_tamu2 = document.getElementById("lamp_tamu2");
    let lampu_tamu3 = document.getElementById("lamp_tamu3");
    let lampu_tamu4 = document.getElementById("lamp_tamu4");
    
    // toggle ruangan keluarga
    let toggle_klrg1 = document.getElementById("tgl_klrg1");
    let toggle_klrg2 = document.getElementById("tgl_klrg2");
    let toggle_klrg3 = document.getElementById("tgl_klrg3");
    // toggle ruangan makan
    let toggle_makan1 = document.getElementById("tgl_makan1");
    // toggle ruangan tidur
    let toggle_tidur1 = document.getElementById("tgl_tidur1");
    let toggle_tidur2 = document.getElementById("tgl_tidur2");
    // toggle ruangan tamu
    let toggle_tamu1 = document.getElementById("tgl_tamu1");
    let toggle_tamu2 = document.getElementById("tgl_tamu2");
    let toggle_tamu3 = document.getElementById("tgl_tamu3");
    let toggle_tamu4 = document.getElementById("tgl_tamu4");

    // toggle all lampu ruangan
    let semua_keluarga = document.getElementById("all_keluarga");
    let semua_makan = document.getElementById("all_makan");
    let semua_tidur = document.getElementById("all_tidur");
    let semua_tamu = document.getElementById("all_tamu");

    // if else ruangan keluarga
    if (toggle_klrg1.checked) {
        lampu_klrg1.src = "asset/images/on.gif";
    } else {
        lampu_klrg1.src = "asset/images/off.gif";
    }

    if (toggle_klrg2.checked) {
        lampu_klrg2.src = "asset/images/on.gif";
    } else {
        lampu_klrg2.src = "asset/images/off.gif";
    }

    if (toggle_klrg3.checked) {
        lampu_klrg3.src = "asset/images/on.gif";
    } else {
        lampu_klrg3.src = "asset/images/off.gif";
    }
    // if else ruangan makan
    if (toggle_makan1.checked) {
        lampu_makan1.src = "asset/images/on.gif";
    } else {
        lampu_makan1.src = "asset/images/off.gif";
    }
    // if else ruangan tidur
    if (toggle_tidur1.checked) {
        lampu_tidur1.src = "asset/images/on.gif";
    } else {
        lampu_tidur1.src = "asset/images/off.gif";
    }

    if (toggle_tidur2.checked) {
        lampu_tidur2.src = "asset/images/on.gif";
    } else {
        lampu_tidur2.src = "asset/images/off.gif";
    }
    // if else ruangan tamu
    if (toggle_tamu1.checked) {
        lampu_tamu1.src = "asset/images/on.gif";
    } else {
        lampu_tamu1.src = "asset/images/off.gif";
    }

    if (toggle_tamu2.checked) {
        lampu_tamu2.src = "asset/images/on.gif";
    } else {
        lampu_tamu2.src = "asset/images/off.gif";
    }

    if (toggle_tamu3.checked) {
        lampu_tamu3.src = "asset/images/on.gif";
    } else {
        lampu_tamu3.src = "asset/images/off.gif";
    }

    if (toggle_tamu4.checked) {
        lampu_tamu4.src = "asset/images/on.gif";
    } else {
        lampu_tamu4.src = "asset/images/off.gif";
    }

    // cek kontrol all lampu ruang keluarga
    if (toggle_klrg1.checked && toggle_klrg2.checked && toggle_klrg3.checked) {
        semua_keluarga.checked = true;
    } else {
        semua_keluarga.checked = false;
    }
    // cek kontrol all lampu ruang makan
    if (toggle_makan1.checked) {
        semua_makan.checked = true;
    } else {
        semua_makan.checked = false;
    }
    // cek kontrol all lampu ruang tidur
    if (toggle_tidur1.checked && toggle_tidur2.checked) {
        semua_tidur.checked = true;
    } else {
        semua_tidur.checked = false;
    }
    // cek kontrol all lampu ruang tamu
    if (toggle_tamu1.checked && toggle_tamu2.checked && toggle_tamu3.checked && toggle_tamu4.checked) {
        semua_tamu.checked = true;
    } else {
        semua_tamu.checked = false;
    }
}

function kontrol_all_keluarga() {
    // lampu ruangan keluarga
    let lampu_klrg1 = document.getElementById("lamp_klrg1");
    let lampu_klrg2 = document.getElementById("lamp_klrg2");
    let lampu_klrg3 = document.getElementById("lamp_klrg3");

    // toggle ruangan keluarga
    let toggle_klrg1 = document.getElementById("tgl_klrg1");
    let toggle_klrg2 = document.getElementById("tgl_klrg2");
    let toggle_klrg3 = document.getElementById("tgl_klrg3");

    // toggle semua lampu di ruang keluarga
    let semua_keluarga = document.getElementById("all_keluarga");

    // if else semua lampu di ruang keluarga
    if (semua_keluarga.checked) {
        lampu_klrg1.src = "asset/images/on.gif";
        lampu_klrg2.src = "asset/images/on.gif";
        lampu_klrg3.src = "asset/images/on.gif";
        toggle_klrg1.checked = true;
        toggle_klrg2.checked = true;
        toggle_klrg3.checked = true;
    } else {
        lampu_klrg1.src = "asset/images/off.gif";
        lampu_klrg2.src = "asset/images/off.gif";
        lampu_klrg3.src = "asset/images/off.gif";
        toggle_klrg1.checked = false;
        toggle_klrg2.checked = false;
        toggle_klrg3.checked = false;
    }
}

function kontrol_all_makan() {
    // lampu ruangan makan
    let lampu_makan1 = document.getElementById("lamp_makan1");

    // toggle ruangan makan
    let toggle_makan1 = document.getElementById("tgl_makan1");

    // toggle semua lampu di ruang makan
    let semua_makan = document.getElementById("all_makan");

    // if else semua lampu di ruang makan
    if (semua_makan.checked) {
        lampu_makan1.src = "asset/images/on.gif";
        toggle_makan1.checked = true;
    } else {
        lampu_makan1.src = "asset/images/off.gif";
        toggle_makan1.checked = false;
    }
}

function kontrol_all_tidur() {
    // lampu ruangan tidur
    let lampu_tidur1 = document.getElementById("lamp_tidur1");
    let lampu_tidur2 = document.getElementById("lamp_tidur2");

    // toggle ruangan tidur
    let toggle_tidur1 = document.getElementById("tgl_tidur1");
    let toggle_tidur2 = document.getElementById("tgl_tidur2");

    // toggle semua lampu di ruang tidur
    let semua_tidur = document.getElementById("all_tidur");

    // if else semua lampu di ruang tidur
    if (semua_tidur.checked) {
        lampu_tidur1.src = "asset/images/on.gif";
        lampu_tidur2.src = "asset/images/on.gif";
        toggle_tidur1.checked = true;
        toggle_tidur2.checked = true;
    } else {
        lampu_tidur1.src = "asset/images/off.gif";
        lampu_tidur2.src = "asset/images/off.gif";
        toggle_tidur1.checked = false;
        toggle_tidur2.checked = false;
    }
}

function kontrol_all_tamu() {
    // lampu ruangan tamu
    let lampu_tamu1 = document.getElementById("lamp_tamu1");
    let lampu_tamu2 = document.getElementById("lamp_tamu2");
    let lampu_tamu3 = document.getElementById("lamp_tamu3");
    let lampu_tamu4 = document.getElementById("lamp_tamu4");

    // toggle ruangan tamu
    let toggle_tamu1 = document.getElementById("tgl_tamu1");
    let toggle_tamu2 = document.getElementById("tgl_tamu2");
    let toggle_tamu3 = document.getElementById("tgl_tamu3");
    let toggle_tamu4 = document.getElementById("tgl_tamu4");

    // toggle semua lampu di ruang tamu
    let semua_tamu = document.getElementById("all_tamu");

    // if else semua lampu di ruang tamu
    if (semua_tamu.checked) {
        lampu_tamu1.src = "asset/images/on.gif";
        lampu_tamu2.src = "asset/images/on.gif";
        lampu_tamu3.src = "asset/images/on.gif";
        lampu_tamu4.src = "asset/images/on.gif";
        toggle_tamu1.checked = true;
        toggle_tamu2.checked = true;
        toggle_tamu3.checked = true;
        toggle_tamu4.checked = true;
    } else {
        lampu_tamu1.src = "asset/images/off.gif";
        lampu_tamu2.src = "asset/images/off.gif";
        lampu_tamu3.src = "asset/images/off.gif";
        lampu_tamu4.src = "asset/images/off.gif";
        toggle_tamu1.checked = false;
        toggle_tamu2.checked = false;
        toggle_tamu3.checked = false;
        toggle_tamu4.checked = false;
    }
}