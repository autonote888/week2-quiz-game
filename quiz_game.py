from default_quizzes import get_default_quizzes
from quiz import Quiz


class QuizGame:
    def __init__(self):
        self.quizzes = get_default_quizzes()
        self.best_score = None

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

    # ---------- Menu ----------
    def show_menu(self):
        print("=" * 40)
        print(" Quiz Wisata Bondowoso")
        print("=" * 40)
        print("1. Play Quiz")
        print("2. Add Quiz")
        print("3. Quiz List")
        print("4. Check Score")
        print("5. Exit")
        print("=" * 40)

    # ---------- Fitur ----------
    def play_quiz(self):
        if len(self.quizzes) == 0:
            print("Belum ada kuis. Tambahkan kuis terlebih dahulu.")
            return

        correct_count = 0
        total = len(self.quizzes)

        for number, quiz in enumerate(self.quizzes, start=1):
            quiz.display(number)
            user_answer = self.get_number("Jawaban (1-4): ", 1, 4)

            if quiz.is_correct(user_answer):
                print("✅ Benar!")
                correct_count += 1
            else:
                correct_choice = quiz.choices[quiz.answer - 1]
                print(f"❌ Salah. Jawaban yang benar: {quiz.answer}. {correct_choice}")

        score = round(correct_count / total * 100)

        print("\n" + "=" * 40)
        print(f" Hasil: {correct_count} dari {total} benar")
        print(f" Skor : {score}")
        print("=" * 40)

        self.update_best_score(score)

    def add_quiz(self):
        print("\n=== Tambah Kuis Baru ===")
        question = self.get_text("Pertanyaan: ")

        choices = []
        for i in range(1, 5):
            choice = self.get_text(f"Pilihan {i}: ")
            choices.append(choice)

        answer = self.get_number("Nomor jawaban yang benar (1-4): ", 1, 4)

        self.quizzes.append(Quiz(question, choices, answer))
        print(f"✅ Kuis berhasil ditambahkan! Total kuis sekarang: {len(self.quizzes)}")

    def show_quiz_list(self):
        if len(self.quizzes) == 0:
            print("Belum ada kuis yang tersimpan.")
            return

        print("\n=== Daftar Kuis ===")
        for number, quiz in enumerate(self.quizzes, start=1):
            print(f"{number}. {quiz.question}")
        print(f"\nTotal: {len(self.quizzes)} kuis")

    def update_best_score(self, score):
        if self.best_score is None or score > self.best_score:
            self.best_score = score
            print(f"🏆 Selamat! Skor terbaik baru: {score}")

    def show_best_score(self):
        if self.best_score is None:
            print("Belum ada skor. Mainkan kuis terlebih dahulu.")
        else:
            print(f"🏆 Skor terbaik Anda: {self.best_score}")

    # ---------- Loop utama ----------
    def run(self):
        try:
            while True:
                self.show_menu()
                choice = self.get_number("Pilih: ", 1, 5)

                if choice == 1:
                    self.play_quiz()
                elif choice == 2:
                    self.add_quiz()
                elif choice == 3:
                    self.show_quiz_list()
                elif choice == 4:
                    self.show_best_score()
                else:
                    print("Terima kasih sudah bermain. Sampai jumpa!")
                    break
        except (KeyboardInterrupt, EOFError):
            print("\nProgram dihentikan. Sampai jumpa!")