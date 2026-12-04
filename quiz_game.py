import json
import os
import random
from datetime import datetime

from default_quizzes import get_default_quizzes
from quiz import Quiz

# state.json selalu berada di folder utama proyek (folder yang sama dengan file ini)
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json")

# Bonus 60: pengurangan skor setiap kali memakai hint
HINT_PENALTY = 5


class QuizGame:
    def __init__(self):
        self.quizzes = []
        self.best_score = None
        self.history = []
        self.load_state()

    # ---------- Simpan dan muat file ----------
    def load_state(self):
        if not os.path.exists(STATE_FILE):
            print("File data belum ada. Menggunakan kuis bawaan.")
            self.quizzes = get_default_quizzes()
            self.best_score = None
            self.history = []
            return

        try:
            with open(STATE_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            quizzes = []
            for item in data["quizzes"]:
                quizzes.append(Quiz.from_dict(item))

            best_score = data["best_score"]
            if best_score is not None and not isinstance(best_score, int):
                raise ValueError("best_score tidak valid")

            # Bonus 62: history boleh tidak ada (file lama), maka pakai list kosong
            history = data.get("history", [])
            if not isinstance(history, list):
                raise ValueError("history tidak valid")

            self.quizzes = quizzes
            self.best_score = best_score
            self.history = history
            print(f"Data dimuat: {len(self.quizzes)} kuis.")

        except (json.JSONDecodeError, KeyError, TypeError, ValueError, OSError) as error:
            print(f"⚠️ File data rusak atau tidak bisa dibaca ({error}).")
            print("Kuis bawaan dipulihkan.")
            self.quizzes = get_default_quizzes()
            self.best_score = None
            self.history = []
            self.save_state()

    def save_state(self):
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "best_score": self.best_score,
            "history": self.history,
        }

        try:
            with open(STATE_FILE, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=2)
        except OSError as error:
            print(f"⚠️ Gagal menyimpan data: {error}")

    # ---------- Input ----------
    def get_number(self, prompt, min_value, max_value):
        while True:
            text = input(prompt).strip()

            if text == "":
                print("Input kosong. Silakan masukkan angka.")
                continue

            try:
                number = int(text)
            except ValueError:
                print("Input tidak valid. Masukkan angka, bukan huruf.")
                continue

            if number < min_value or number > max_value:
                print(f"Masukkan angka dari {min_value} sampai {max_value}.")
                continue

            return number

    def get_text(self, prompt):
        while True:
            text = input(prompt).strip()

            if text == "":
                print("Input tidak boleh kosong. Silakan isi lagi.")
                continue

            return text

    def get_yes_no(self, prompt):
        while True:
            text = self.get_text(prompt).lower()

            if text in ("y", "ya"):
                return True
            if text in ("n", "tidak"):
                return False

            print("Ketik y (ya) atau n (tidak).")

    # ---------- Menu ----------
    def show_menu(self):
        print("=" * 40)
        print(" Quiz Wisata Bondowoso")
        print("=" * 40)
        print("1. Play Quiz")
        print("2. Add Quiz")
        print("3. Quiz List")
        print("4. Check Score")
        print("5. Delete Quiz")
        print("6. Exit")
        print("=" * 40)

    # ---------- Fitur ----------
    def ask_answer(self, quiz):
        """Bonus 60: minta jawaban; 0 = lihat hint. Mengembalikan (jawaban, pakai_hint)."""
        used_hint = False

        while True:
            user_answer = self.get_number("Jawaban (1-4, 0 = hint): ", 0, 4)

            if user_answer != 0:
                return user_answer, used_hint

            if not quiz.has_hint():
                print("Soal ini tidak memiliki petunjuk.")
            elif used_hint:
                print(f"💡 Petunjuk: {quiz.hint}")
            else:
                used_hint = True
                print(f"💡 Petunjuk: {quiz.hint}  (skor -{HINT_PENALTY})")

    def play_quiz(self):
        if len(self.quizzes) == 0:
            print("Belum ada kuis. Tambahkan kuis terlebih dahulu.")
            return

        # Bonus 58: acak urutan soal (salinan saja, urutan asli tidak berubah)
        selected_quizzes = self.quizzes.copy()
        random.shuffle(selected_quizzes)

        # Bonus 59: pengguna memilih jumlah soal
        max_count = len(selected_quizzes)
        count = self.get_number(f"Berapa soal yang ingin dimainkan? (1-{max_count}): ", 1, max_count)
        selected_quizzes = selected_quizzes[:count]

        correct_count = 0
        hints_used = 0
        total = len(selected_quizzes)

        for number, quiz in enumerate(selected_quizzes, start=1):
            quiz.display(number)
            user_answer, used_hint = self.ask_answer(quiz)

            if used_hint:
                hints_used += 1

            if quiz.is_correct(user_answer):
                print("✅ Benar!")
                correct_count += 1
            else:
                correct_choice = quiz.choices[quiz.answer - 1]
                print(f"❌ Salah. Jawaban yang benar: {quiz.answer}. {correct_choice}")

        base_score = round(correct_count / total * 100)
        score = max(0, base_score - hints_used * HINT_PENALTY)

        print("\n" + "=" * 40)
        print(f" Hasil: {correct_count} dari {total} benar")
        if hints_used > 0:
            print(f" Hint dipakai: {hints_used} kali (-{hints_used * HINT_PENALTY})")
        print(f" Skor : {score}")
        print("=" * 40)

        self.add_history(total, correct_count, hints_used, score)
        self.update_best_score(score)

    def add_quiz(self):
        print("\n=== Tambah Kuis Baru ===")
        question = self.get_text("Pertanyaan: ")

        choices = []
        for i in range(1, 5):
            choice = self.get_text(f"Pilihan {i}: ")
            choices.append(choice)

        answer = self.get_number("Nomor jawaban yang benar (1-4): ", 1, 4)
        hint = input("Petunjuk/hint (boleh dikosongkan, tekan Enter): ").strip()

        self.quizzes.append(Quiz(question, choices, answer, hint))
        self.save_state()
        print(f"✅ Kuis berhasil ditambahkan dan disimpan! Total kuis sekarang: {len(self.quizzes)}")

    def show_quiz_list(self):
        if len(self.quizzes) == 0:
            print("Belum ada kuis yang tersimpan.")
            return

        print("\n=== Daftar Kuis ===")
        for number, quiz in enumerate(self.quizzes, start=1):
            mark = " 💡" if quiz.has_hint() else ""
            print(f"{number}. {quiz.question}{mark}")
        print(f"\nTotal: {len(self.quizzes)} kuis  (💡 = punya petunjuk)")

    # Bonus 61: hapus kuis
    def delete_quiz(self):
        if len(self.quizzes) == 0:
            print("Belum ada kuis yang bisa dihapus.")
            return

        self.show_quiz_list()
        number = self.get_number(
            f"Nomor kuis yang ingin dihapus (1-{len(self.quizzes)}, 0 = batal): ",
            0,
            len(self.quizzes),
        )

        if number == 0:
            print("Penghapusan dibatalkan.")
            return

        quiz = self.quizzes[number - 1]
        print(f"Kuis yang dipilih: {quiz.question}")

        if not self.get_yes_no("Yakin ingin menghapus? (y/n): "):
            print("Penghapusan dibatalkan.")
            return

        self.quizzes.pop(number - 1)
        self.save_state()
        print(f"🗑️ Kuis berhasil dihapus. Sisa kuis: {len(self.quizzes)}")

    # Bonus 62: simpan catatan setiap permainan
    def add_history(self, total, correct_count, hints_used, score):
        record = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total": total,
            "correct": correct_count,
            "hints": hints_used,
            "score": score,
        }
        self.history.append(record)
        self.save_state()

    def update_best_score(self, score):
        if self.best_score is None or score > self.best_score:
            self.best_score = score
            self.save_state()
            print(f"🏆 Selamat! Skor terbaik baru: {score}")

    def show_best_score(self):
        if self.best_score is None:
            print("Belum ada skor. Mainkan kuis terlebih dahulu.")
            return

        print(f"🏆 Skor terbaik Anda: {self.best_score}")

        if len(self.history) == 0:
            return

        print("\n=== Riwayat Permainan ===")
        print(f"{'No':<4}{'Tanggal & Waktu':<22}{'Benar':<8}{'Hint':<6}{'Skor':<5}")
        for number, record in enumerate(self.history, start=1):
            result = f"{record['correct']}/{record['total']}"
            hints = record.get("hints", 0)   # catatan lama belum punya kolom hint
            print(f"{number:<4}{record['date']:<22}{result:<8}{hints:<6}{record['score']:<5}")

    # ---------- Loop utama ----------
    def run(self):
        try:
            while True:
                self.show_menu()
                choice = self.get_number("Pilih: ", 1, 6)

                if choice == 1:
                    self.play_quiz()
                elif choice == 2:
                    self.add_quiz()
                elif choice == 3:
                    self.show_quiz_list()
                elif choice == 4:
                    self.show_best_score()
                elif choice == 5:
                    self.delete_quiz()
                else:
                    self.save_state()
                    print("Data disimpan. Terima kasih sudah bermain. Sampai jumpa!")
                    break
        except (KeyboardInterrupt, EOFError):
            self.save_state()
            print("\nProgram dihentikan. Data disimpan. Sampai jumpa!")