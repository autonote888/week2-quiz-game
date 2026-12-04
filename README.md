# Week 2 Quiz Game
# Quiz Wisata Bondowoso 🏞️

🇮🇩 Game kuis berbasis terminal dengan Python tentang tempat wisata di Bondowoso, Jawa Timur.

🇬🇧 A terminal-based quiz game built with Python about tourist destinations in Bondowoso, East Java, Indonesia.

🇰🇷 인도네시아 동부 자바 본도워소의 관광지를 주제로 한 Python 터미널 퀴즈 게임입니다.

---

## 1. Ikhtisar Proyek
Program konsol Python untuk bermain kuis pilihan ganda tentang wisata Bondowoso.
Pengguna dapat memainkan kuis, menambah kuis baru, melihat daftar kuis, dan mengecek skor terbaik.
Data kuis dan skor terbaik disimpan ke file `state.json`, sehingga tetap ada setelah program ditutup.

Proyek ini dibuat untuk **Misi 2: Membuat Game Kuis dengan Python**, dengan latihan:
- Sintaks dasar Python (variabel, kondisi, perulangan, fungsi)
- Kelas dan objek (`Quiz`, `QuizGame`)
- Input/output file JSON dengan encoding UTF-8 dan penanganan error `try / except`
- Git dan GitHub (commit, branch, merge, clone, pull)

## 2. Topik Kuis dan Alasan
**Topik:** Tempat wisata di Bondowoso (sebagai tempat liburan alternatif di Indonesia)

**Alasan:**
Saya adalah penduduk asli Bondowoso, sehingga saya mengenal dan memahami wilayah serta tempat-tempat wisatanya secara langsung.
Bondowoso memiliki banyak destinasi menarik, seperti Kawah Ijen, Kawah Wurung, dan situs megalitikum, tetapi namanya belum seterkenal daerah wisata lain di Indonesia.
Melalui kuis ini, saya ingin mengenalkan kekayaan wisata Bondowoso kepada lebih banyak orang.

## 3. Cara Menjalankan
**Persyaratan:** Python 3.10 atau lebih tinggi. Tidak memerlukan pustaka eksternal.

```bash
git clone https://github.com/autonote888/week2-quiz-game.git
cd week2-quiz-game
python main.py
```

## 4. Daftar Fitur
| No | Menu | Penjelasan |
|---|---|---|
| 1 | Play Quiz | Mainkan semua kuis satu per satu, lihat benar/salah, lalu hasil akhir (jumlah benar dan skor 0-100) |
| 2 | Add Quiz | Tambah kuis baru (pertanyaan, 4 pilihan, nomor jawaban), langsung disimpan ke file |
| 3 | Quiz List | Lihat daftar semua pertanyaan yang tersimpan |
| 4 | Check Score | Lihat skor terbaik (diperbarui otomatis jika skor baru lebih tinggi) |
| 5 | Exit | Simpan data lalu keluar |

**Penanganan input dan error:**
- Spasi di depan/belakang input dihapus otomatis (contoh: `' 1 '` dianggap `1`)
- Input kosong, bukan angka (`abc`), atau di luar rentang (`9`, `0`) → muncul pesan dan diminta input lagi
- `Ctrl+C` / akhir input (EOF) → data disimpan, lalu program keluar dengan aman tanpa crash
- `state.json` tidak ada → memakai kuis bawaan
- `state.json` rusak → muncul pesan, kuis bawaan dipulihkan

## 5. Struktur File
```
week2-quiz-game/
├── main.py              # Titik mulai program (jalankan file ini)
├── quiz_game.py         # Kelas QuizGame: menu, fitur, simpan/muat state.json
├── quiz.py              # Kelas Quiz: satu soal (tampilkan, cek jawaban, konversi dict)
├── default_quizzes.py   # Data kuis bawaan tentang wisata Bondowoso
├── state.json           # File data (kuis dan skor terbaik)
├── README.md            # Dokumentasi proyek
└── .gitignore           # Daftar file yang tidak di-commit
```

## 6. File Data: `state.json`
- **Lokasi:** folder utama (root) proyek, yaitu `state.json`
- **Encoding:** UTF-8
- **Peran:** menyimpan daftar kuis dan skor terbaik agar tetap ada setelah program ditutup.
  File dibaca saat program mulai, dan ditulis saat kuis ditambahkan, saat ada skor terbaik baru, saat Exit, dan saat Ctrl+C.
- **Struktur:**

```json
{
  "quizzes": [
    {
      "question": "Bondowoso terkenal dengan makanan khas dari singkong yang difermentasi. Karena itu Bondowoso dijuluki kota apa?",
      "choices": ["Kota Apel", "Kota Tape", "Kota Reog", "Kota Batik"],
      "answer": 2
    }
  ],
  "best_score": 88
}
```

| Kunci | Tipe | Penjelasan |
|---|---|---|
| `quizzes` | list | Daftar kuis |
| `question` | str | Teks pertanyaan |
| `choices` | list (4 str) | Empat pilihan jawaban |
| `answer` | int (1-4) | Nomor pilihan yang benar |
| `best_score` | int atau `null` | Skor terbaik (0-100); `null` jika belum pernah bermain |


## 7. Catatan Latihan Git
Baris ini ditambahkan dari folder hasil `git clone`, lalu diambil ke folder asli dengan `git pull`.