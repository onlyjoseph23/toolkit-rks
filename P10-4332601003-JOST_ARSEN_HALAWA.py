# Nama Lengkap: JOST ARSEN HALAWA
# NIM: 4332601003
# Kelas: 1 PAGI A

import hashlib
import os


# Fungsi hash dari Pekan IX
def hitung_sha256(nama_berkas):
    with open(nama_berkas, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# Soal 3:
def muat_ports(nama_berkas):
    ports = []
    try:
        with open(nama_berkas, "r") as f:
            for line in f:
                item = line.strip()
                if item:
                    ports.append(item)
    except FileNotFoundError:
        print(f"{nama_berkas} tidak ada, mulai dengan data kosong.")
    return ports


# Soal 1: 

def cek_integritas(nama_berkas):
    # Pakai awalan baseline- biar mudah dibedakan dari file aslinya
    baseline = "baseline-" + nama_berkas
    try:
        hash_sekarang = hitung_sha256(nama_berkas)
    except FileNotFoundError:
        print(f"{nama_berkas} tidak ditemukan.")
        return
    if not os.path.exists(baseline):
        with open(baseline, "w") as f:
            f.write(hash_sekarang)
        print(f"Baseline disimpan ke {baseline}")
    else:
        with open(baseline, "r") as f:
            hash_lama = f.read().strip()
        if hash_sekarang == hash_lama:
            print(f"AMAN: {nama_berkas} tidak berubah.")
        else:
            print(f"PERINGATAN: {nama_berkas} berubah!")


# Soal 3
ports = muat_ports("ports.txt")

while True:
    pilihan = input("Pilih [1/2/3/0]: ")
    if pilihan == "1":
        if not ports:
            print("Belum ada port untuk dicek.")
        else:
            for p in ports:
                print("Port:", p)
    elif pilihan == "2":
        print("Menu 2")
    elif pilihan == "3":
        nama = input("Nama berkas: ")
        cek_integritas(nama)
    elif pilihan == "0":
        break
    else:
        print("Pilihan tidak valid. Silakan pilih 1, 2, 3, atau 0")