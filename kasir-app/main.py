# main.py
nama = input("Masukkan nama barang: ")
jumlah = int(input("Masukkan jumlah: "))
harga = int(input("Masukkan harga: "))

total = jumlah * harga
print("Total:", total)

bayar = int(input("Bayar: "))
kembalian = bayar - total
print("Kembalian:", kembalian)