# 1. Deklarasi Variabel dan Tipe Data
nama_lengkap = "Lutfi Braja Munirozaman"      # string
umur = 22                          # integer
tinggi_badan = 170.1               # float
is_student = True                  # boolean
hobi = ["Membaca", "Coding", "Gaming", "Olahraga", "Musik"]  # list

print("=== Variabel dan Tipe Data ===")
print(f"Nama: {nama_lengkap} ({type(nama_lengkap)})")
print(f"Umur: {umur} ({type(umur)})")
print(f"Tinggi: {tinggi_badan} ({type(tinggi_badan)})")
print(f"Pelajar: {is_student} ({type(is_student)})")
print(f"Hobi: {hobi} ({type(hobi)})\n")

# 2. Manipulasi String
print("=== Manipulasi String ===")
pesan = "Halo, selamat belajar Python!"
print("Pesan asli:", pesan)
teks_tambahan = " Semoga sukses."
gabungan = pesan + teks_tambahan
print("Gabungan string:", gabungan)
print("Panjang string gabungan:", len(gabungan))
print("Huruf besar:", gabungan.upper())
print("Huruf kecil:", gabungan.lower(), "\n")

# 3. Operasi Matematika Sederhana
print("=== Operasi Matematika ===")
a = 15
b = 4
print(f"a = {a}, b = {b}")
print("Penjumlahan (a + b):", a + b)
print("Pengurangan (a - b):", a - b)
print("Perkalian (a * b):", a * b)
print("Pembagian (a / b):", a / b)
print("Pembagian Bulat (a // b):", a // b)
print("Sisa Bagi (a % b):", a % b, "\n")

# 4. List dan Akses Elemen
print("=== List dan Akses Elemen ===")
buah = ["Apel", "Jeruk", "Mangga", "Pisang", "Anggur"]
print("List awal:", buah)
print("Elemen pertama:", buah[0])
print("Elemen ketiga:", buah[2])

buah.append("Semangka")
print("Setelah ditambah (append):", buah)

buah.remove("Jeruk")
print("Setelah dihapus (remove 'Jeruk'):", buah)

item_dihapus = buah.pop()
print(f"Setelah pop() item yang terhapus ({item_dihapus}):", buah, "\n")

# 5. Penggunaan Input dari User
print("=== Input User ===")
nama_user = input("Masukkan nama Anda: ")
umur_user = input("Masukkan umur Anda: ")
print(f"Halo, nama saya {nama_user} dan umur saya {umur_user} tahun.")
