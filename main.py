import kasir

# MODUL
Keranjang = []  # langsung pakai Keranjang, jangan KKeranjang

Keranjang = kasir.tambah_barang(Keranjang, "mie goreng", 3500)
Keranjang = kasir.tambah_barang(Keranjang, "nutrisari", 4000)

total = kasir.hitung_total(Keranjang)
print("Total Belanja = ", total)

bayar = 10000  # harus ditulis tanpa titik
kembali = kasir.kembalian(total, bayar)

print("Uang Bayar = ", bayar)
print("Kembalian = ", kembali)

# PACKAGE
from kasir import tambah_barang, hitung_total, kembalian

Keranjang = []  # reset keranjang

Keranjang = tambah_barang(Keranjang, "geprek", 25000)
Keranjang = tambah_barang(Keranjang, "momoyo", 15000)

total = hitung_total(Keranjang)
print("\nTotal Belanja = ", total)

bayar = 100000
kembali = kembalian(total, bayar)

print("Uang Bayar = ", bayar)
print("Kembalian = ", kembali)
