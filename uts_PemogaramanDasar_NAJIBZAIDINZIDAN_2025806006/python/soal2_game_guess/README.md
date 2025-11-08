# 🎮 Game Tebak Angka Multi-Player

## Deskripsi Program

Game Tebak Angka Multi-Player adalah permainan interaktif berbasis terminal yang menantang pemain untuk menebak angka acak dalam rentang tertentu. Program ini mendukung mode single player maupun multiplayer, dilengkapi dengan sistem level kesulitan dan papan skor untuk melacak performa pemain.

## Struktur Program

Program ini terdiri dari 3 file Python yang terintegrasi:

1. **main.py** - File utama untuk menjalankan game dan mengatur alur multiplayer
2. **game.py** - Modul logika permainan, level, dan mekanisme tebak angka
3. **scoreboard.py** - Modul manajemen skor pemain

## Fitur Utama

### 1. Mode Multi-Player
- Mendukung 1 pemain atau lebih
- Setiap pemain bermain secara bergantian
- Input nama pemain kustom atau otomatis (Pemain1, Pemain2, dst.)

### 2. Sistem Level Bertingkat
Game memiliki 3 level kesulitan dengan karakteristik berbeda:

| Level | Rentang Angka | Percobaan | Multiplier Skor |
|-------|---------------|-----------|-----------------|
| 1     | 1 - 10        | 3 kali    | 50 poin         |
| 2     | 1 - 50        | 5 kali    | 20 poin         |
| 3     | 1 - 100       | 7 kali    | 10 poin         |

**Formula Skor:** `Skor = Sisa Percobaan × Multiplier`

### 3. Mekanisme Permainan
- Sistem tebak angka dengan hint "Terlalu kecil" atau "Terlalu besar"
- Validasi input untuk memastikan tebakan dalam rentang yang valid
- Sistem percobaan terbatas sesuai level
- Skor berdasarkan efisiensi (semakin cepat menebak, semakin tinggi skor)

### 4. Scoreboard System
- **Persistensi Data**: Skor disimpan dalam file JSON (`scores.json`)
- **Akumulasi Skor**: Skor pemain bertambah setiap kali bermain
- **Top 5 Leaderboard**: Menampilkan 5 pemain dengan skor tertinggi
- **Auto-save**: Otomatis menyimpan skor setelah setiap permainan
- **Error Handling**: Menangani kesalahan baca/tulis file dengan graceful

**Format Penyimpanan:**
```json
{
  "Alice": 350,
  "Bob": 220,
  "Charlie": 150
}
```

### 5. User Interface
- Menggunakan **colorama** untuk tampilan berwarna di terminal
- Emoji untuk pengalaman visual yang menarik
- Pesan error yang informatif dengan warna berbeda
- Validasi input yang ketat untuk mencegah kesalahan

## Cara Menjalankan Program

### Persyaratan Sistem
- Python 3.6 atau lebih baru
- Library `colorama` terinstal

### Instalasi Dependencies

```bash
pip install colorama
```

### Menjalankan Game

1. **Pastikan semua file berada dalam satu folder:**
   ```
   game_folder/
   ├── main.py
   ├── game.py
   ├── scoreboard.py
   └── scores.json (akan dibuat otomatis)
   ```

2. **Jalankan program dari terminal:**
   ```bash
   python main.py
   ```

3. **Ikuti instruksi di layar:**
   - Masukkan jumlah pemain
   - Masukkan nama setiap pemain
   - Pilih level kesulitan
   - Mainkan game untuk setiap pemain
   - Lihat papan skor di akhir permainan

## Contoh Gameplay

```
🎮 SELAMAT DATANG DI GAME TEBAK ANGKA MULTI-PLAYER 🎮

Berapa pemain (1 untuk single player)? 2
Nama pemain 1: Alice
Nama pemain 2: Bob

=== Giliran Alice ===

Pilih Level Permainan:
1. Level 1 (1–10) – 3 percobaan
2. Level 2 (1–50) – 5 percobaan
3. Level 3 (1–100) – 7 percobaan
Masukkan level (1/2/3): 1

🎯 Alice, tebak angka antara 1–10!
Kamu punya 3 percobaan.

👉 Masukkan tebakan: 5
📈 Terlalu besar! (2 tersisa)
👉 Masukkan tebakan: 3
📉 Terlalu kecil! (1 tersisa)
👉 Masukkan tebakan: 4
🎉 Benar! Angkanya 4. Kamu menang dengan 1 sisa percobaan.
🏆 Skor: 50 poin!
Total skor Alice telah diperbarui!

=== Giliran Bob ===
[Gameplay Bob...]

🎉 Permainan selesai!

=== TOP 5 SCORE ===
1. Alice – 200 pts
2. Bob – 150 pts
3. Charlie – 100 pts
4. Diana – 70 pts
5. Eve – 50 pts
```

## Detail Mekanisme Permainan

### Alur Permainan
1. **Pemilihan Level**: Pemain memilih tingkat kesulitan (1-3)
2. **Generate Angka Acak**: Sistem membuat angka rahasia dalam rentang level
3. **Proses Tebakan**: 
   - Pemain memasukkan tebakan
   - Sistem memberikan hint: "Terlalu kecil" atau "Terlalu besar"
   - Percobaan berkurang setiap tebakan salah
4. **Penyelesaian**:
   - **MENANG**: Tebakan benar → Hitung skor berdasarkan sisa percobaan
   - **KALAH**: Percobaan habis → Skor 0

### Sistem Penilaian

**Contoh Perhitungan Skor:**
- **Level 1** (multiplier 50):
  - Berhasil dengan 3 sisa percobaan: `3 × 50 = 150 poin`
  - Berhasil dengan 1 sisa percobaan: `1 × 50 = 50 poin`
  
- **Level 2** (multiplier 20):
  - Berhasil dengan 5 sisa percobaan: `5 × 20 = 100 poin`
  
- **Level 3** (multiplier 10):
  - Berhasil dengan 7 sisa percobaan: `7 × 10 = 70 poin`

**Strategi Skor Tinggi**: Pilih level sulit dan tebak dengan cepat!

### Sistem Scoreboard

**File Penyimpanan**: `scores.json`

**Struktur Data:**
```json
{
  "Alice": 350,
  "Bob": 220,
  "Charlie": 150,
  "Diana": 100
}
```

**Fitur Scoreboard:**
- ✅ **Auto-create**: File `scores.json` dibuat otomatis saat pertama kali bermain
- ✅ **Akumulasi Skor**: Skor pemain bertambah setiap kali menang
- ✅ **Persistent**: Skor tersimpan antar sesi permainan
- ✅ **Top 5 Leaderboard**: Menampilkan 5 pemain teratas berdasarkan total skor
- ✅ **Error Recovery**: Menangani file corrupt/tidak valid dengan membuat data baru

**Mekanisme Update Skor:**
1. Load skor dari `scores.json`
2. Tambahkan skor baru ke total skor pemain
3. Simpan kembali ke file
4. Tampilkan Top 5 di akhir permainan

**Contoh Akumulasi:**
- Alice main 3x: 50 + 100 + 150 = **300 pts**
- Bob main 2x: 100 + 50 = **150 pts**

## Error Handling

Program ini dilengkapi dengan validasi input yang komprehensif:

### Di main.py:
- ⚠️ Validasi jumlah pemain (harus angka positif)
- ⚠️ Nama pemain kosong diganti otomatis dengan "Pemain{nomor}"

### Di game.py:
- ⚠️ Validasi pemilihan level (harus 1, 2, atau 3)
- ⚠️ Validasi tebakan (harus berupa angka)
- ⚠️ Cek rentang tebakan (tidak dihitung sebagai percobaan jika di luar rentang)
- ⚠️ Penanganan input non-numerik dengan pesan error yang jelas

### Di scoreboard.py:
- ⚠️ Auto-create file `scores.json` jika belum ada
- ⚠️ Penanganan file corrupt dengan try-except
- ⚠️ Gagal simpan tidak menghentikan program
- ⚠️ Encoding UTF-8 untuk support nama dengan karakter khusus

### Pesan Error Berwarna:
- 🔴 **Merah**: Gagal total/kesempatan habis
- 🟡 **Kuning**: Peringatan input tidak valid
- 🔵 **Biru**: Hint tebakan (terlalu besar/kecil)
- 🟢 **Hijau**: Berhasil menebak
- 🟣 **Magenta**: Informasi giliran pemain
- 🔵 **Cyan**: Header dan judul

## Catatan Pengembangan

### Arsitektur Program
Program ini menggunakan arsitektur modular dengan pemisahan tanggung jawab:

- **main.py**: Orchestrator - mengatur alur multiplayer dan input pemain
- **game.py**: Game Logic - menangani mekanisme tebak angka dan level
- **scoreboard.py**: Data Persistence - manajemen penyimpanan skor

### File yang Dihasilkan
- **scores.json**: Database sederhana untuk menyimpan skor pemain
  - Format: Dictionary dengan key=nama pemain, value=total skor
  - Auto-generated saat pertama kali bermain
  - Dapat dihapus untuk reset leaderboard

### Dependencies
- **colorama**: Library untuk warna terminal (cross-platform)
- **json**: Built-in Python untuk serialisasi data
- **random**: Built-in Python untuk generate angka acak
- **os**: Built-in Python untuk operasi file system

### Potensi Pengembangan
1. **Difficulty Multiplier**: Tambah bonus untuk level lebih tinggi
2. **Time-based Scoring**: Skor berdasarkan kecepatan menebak
3. **Hint System**: Hint berbayar yang mengurangi skor
4. **Achievement System**: Badge untuk milestone tertentu
5. **Statistics**: Rata-rata percobaan, win rate, dll.
6. **Database**: Migrasi dari JSON ke SQLite untuk skalabilitas

## Tips Bermain

1. **Pemula**: Mulai dengan Level 1 untuk memahami mekanisme
2. **Strategi Binary Search**: Gunakan teknik pembagian rentang untuk menebak lebih efisien
   - Level 1 (1-10): Mulai dari 5, lalu 3 atau 7, dst.
   - Level 2 (1-50): Mulai dari 25, lalu 12/37, dst.
   - Level 3 (1-100): Mulai dari 50, lalu 25/75, dst.
3. **Maksimalkan Skor**: 
   - Level 1 dengan 3 sisa percobaan = 150 poin (skor tertinggi per ronde)
   - Tebak di tengah rentang untuk hint optimal
4. **Mode Multiplayer**: Ajak teman untuk kompetisi skor
5. **Konsistensi**: Main berkali-kali untuk akumulasi skor di scoreboard
6. **Reset Leaderboard**: Hapus `scores.json` untuk mulai dari nol

## Troubleshooting

### Program tidak berjalan
```bash
# Pastikan Python terinstall
python --version

# Install colorama jika belum
pip install colorama
```

### Error "No module named 'colorama'"
```bash
pip install colorama
```

### Skor tidak tersimpan
- Pastikan folder memiliki write permission
- Cek apakah file `scores.json` ter-lock oleh aplikasi lain
- Periksa error message di terminal (warna merah)

### Reset Scoreboard
```bash
# Hapus file skor
rm scores.json        # Linux/Mac
del scores.json       # Windows
```

---

**Dibuat dengan Python 🐍 | Powered by Colorama 🎨**