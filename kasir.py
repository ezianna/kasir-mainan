# kasir.py

def tambah_barang(daftar, nama, harga):
    daftar.append({"nama": nama, "harga": harga})
    return daftar

def hitung_total(daftar):
    total = 0
    for item in daftar:
        total += item["harga"]
    return total

def kembalian(total, bayar):
    return bayar - total
