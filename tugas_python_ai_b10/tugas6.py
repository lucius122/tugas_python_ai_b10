import os
import numpy as np
import pandas as pd

# (Opsional) set seed agar output konsisten
np.random.seed(42)

# Buat class GradeBook
class GradeBook:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        
    def average(self) -> float:
        return round(float(self.df['nilai'].mean()), 2)
        
    def pass_rate(self, threshold: float = 70.0) -> float:
        total = len(self.df)
        if total == 0:
            return 0.0
        lulus = len(self.df[self.df['nilai'] >= threshold])
        return round((lulus / total) * 100, 2)
        
    def save_summary(self, path: str):
        with open(path, 'a') as f:
            f.write("\n=== RINGKASAN DATA FRAME ===\n")
            f.write(f"Total Baris: {len(self.df)}\n")
            f.write(f"Rata-rata Kelas: {self.average()}\n")
            f.write(f"Persentase Lulus: {self.pass_rate()}%\n")
            f.write(f"Jumlah Lulus: {len(self.df[self.df['status'] == 'LULUS'])}\n")
            f.write(f"Jumlah Tidak Lulus: {len(self.df[self.df['status'] == 'TIDAK LULUS'])}\n")
            
    def __str__(self):
        return f"GradeBook(Total Data: {len(self.df)}, Rata-rata: {self.average()})"

if __name__ == "__main__":
    print("=== NUMPY ===")
    # Buat list nama dan nim terlebih dahulu agar panjangnya bisa digunakan sebagai referensi
    nama_list = ["Lutfi", "Braja", "Munirozaman", "ZubZero", "Scorpion", "JhonyCage", "Kitana", "KungLao", "LiuKang", "Raiden", "Kenshi", "TsungTsang"]
    nim_list = ["A01", "A02", "A03", "A04", "A05", "A06", "A07", "A08", "A09", "A10", "A11", "A12"]
    
    # Buat array NumPy berisi nilai ujian dengan panjang yang sama dengan list nama
    nilai_ujian = np.random.randint(50, 100, size=len(nama_list))
    print("Nilai Ujian (Array):", nilai_ujian)
    
    rata_np = np.mean(nilai_ujian)
    median_np = np.median(nilai_ujian)
    std_np = np.std(nilai_ujian)
    min_np = np.min(nilai_ujian)
    max_np = np.max(nilai_ujian)
    
    print(f"Rata-rata: {rata_np:.2f}")
    print(f"Median: {median_np}")
    print(f"Standar Deviasi: {std_np:.2f}")
    print(f"Nilai Min: {min_np}")
    print(f"Nilai Max: {max_np}")
    
    # Tulis ringkasan numpy ke txt
    filepath = "ringkasan_tugas6.txt"
    with open(filepath, 'w') as f:
        f.write("=== STATISTIK NUMPY ===\n")
        f.write(f"Rata-rata: {rata_np:.2f}\n")
        f.write(f"Median: {median_np}\n")
        f.write(f"Standar Deviasi: {std_np:.2f}\n")
        f.write(f"Nilai Min: {min_np}\n")
        f.write(f"Nilai Max: {max_np}\n")

    print("\n=== PANDAS ===")
    # Buat DataFrame
    data_df = {
        "nama": nama_list,
        "nim": nim_list,
        "nilai": nilai_ujian
    }
    df = pd.DataFrame(data_df)
    
    # Tambahkan kolom baru status
    df['status'] = np.where(df['nilai'] >= 70, "LULUS", "TIDAK LULUS")
    
    # Tampilkan 5 baris pertama
    print(df.head())
    
    print("\n=== OOP: GRADEBOOK ===")
    # Buat objek GradeBook
    gb = GradeBook(df)
    
    # Tampilkan print(obj), average(), pass_rate()
    print(gb)
    print(f"Rata-rata DataFrame: {gb.average()}")
    print(f"Pass Rate: {gb.pass_rate()}%")
    
    # Panggil save_summary()
    gb.save_summary(filepath)
    print(f"\nRingkasan telah disimpan ke {filepath}")
