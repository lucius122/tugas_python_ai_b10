print("=== LIST ===")
data_campuran = [10, "Python", 3.14, True, "Data", 100]
print("List awal:", data_campuran)
print("Elemen pertama:", data_campuran[0])
print("Elemen terakhir:", data_campuran[-1])
print("Slicing [1:4:1]:", data_campuran[1:4:1])

data_campuran.append("Baru")
print("\nSetelah append:", data_campuran)
data_campuran.insert(2, "Sisip")
print("Setelah insert di index 2:", data_campuran)
data_campuran.extend([99, "Ekstra"])
print("Setelah extend:", data_campuran)
data_campuran.pop()
print("Setelah pop:", data_campuran)
data_campuran.remove(3.14)
print("Setelah remove 3.14:", data_campuran)

print("\n=== TUPLE ===")
data_tuple = (1, 2, 3, "A", "B", "C")
print("Tuple:", data_tuple)
print("Panjang tuple:", len(data_tuple))
print("Akses indeks ke-3:", data_tuple[3])

a, b, c, *rest = data_tuple
print("Unpacking: a =", a, ", b =", b, ", c =", c, ", rest =", rest)

print("\n=== SET ===")
set_a = {1, 2, 3, 4, 5, 2, 3} # Duplikat
set_b = {4, 5, 6, 7, 8}
print("Set A (duplikat hilang otomatis):", set_a)
print("Set B:", set_b)
print("Union (|):", set_a | set_b)
print("Intersection (&):", set_a & set_b)
print("Difference (-):", set_a - set_b)
print("Symmetric Difference (^):", set_a ^ set_b)

print("\n=== DICTIONARY ===")
mahasiswa = {"nama": "Lutfi Braja Munirozaman", "nim": "12345", "angkatan": 2026, "kota": "Semarang"}
print("Dict awal:", mahasiswa)

mahasiswa["jurusan"] = "Informatika" # Tambah key
mahasiswa["kota"] = "Semarang"        # Ubah nilai
del mahasiswa["angkatan"]            # Hapus key

print("Dict setelah perubahan:", mahasiswa)
print("Keys:", list(mahasiswa.keys()))
print("Values:", list(mahasiswa.values()))
print("Items:", list(mahasiswa.items()))
print("\nIterasi:")
for k, v in mahasiswa.items():
    print(f"{k}: {v}")

print("\n=== NESTED STRUCTURES ===")
daftar_buku = [
    {"judul": "Bumi", "penulis": "Tere Liye", "tahun": 2014},
    {"judul": "Laskar Pelangi", "penulis": "Andrea Hirata", "tahun": 2005},
    {"judul": "Atomic Habits", "penulis": "James Clear", "tahun": 2018},
    {"judul": "Sapiens", "penulis": "Yuval Noah Harari", "tahun": 2011}
]

print("Daftar semua judul buku:")
for buku in daftar_buku:
    print("-", buku["judul"])

buku_baru = [buku["judul"] for buku in daftar_buku if buku["tahun"] >= 2014]
print("Buku terbit >= 2014:", buku_baru)

print("\n=== COMPREHENSION & UTILITAS ===")
list_genap = [x for x in range(1, 21) if x % 2 == 0]
list_kuadrat = [x**2 for x in range(1, 21)]
print("List genap 1-20:", list_genap)
print("List kuadrat 1-20:", list_kuadrat)

dict_ganjil_genap = {x: "Genap" if x % 2 == 0 else "Ganjil" for x in range(1, 11)}
print("Dict mapping 1-10:", dict_ganjil_genap)

kalimat = "Belajar Python sangat menyenangkan"
set_huruf_unik = {huruf.lower() for huruf in kalimat if huruf != ' '}
print("Set huruf unik lowercase dari kalimat:", set_huruf_unik)

print("\n=== KEANGGOTAAN & PENCARIAN ===")
print("Apakah 10 ada di list_genap?", 10 in list_genap)
print("Apakah 'z' ada di set_huruf_unik?", 'z' in set_huruf_unik)
if "Python" in data_campuran:
    print("Posisi 'Python' di data_campuran ada di index:", data_campuran.index("Python"))
