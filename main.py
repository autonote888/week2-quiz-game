from default_quizzes import get_default_quizzes
from quiz import Quiz


def show_menu():
    print("=" * 40)
    print(" Quiz Wisata Bondowoso")
    print("=" * 40)
    print("1. Play Quiz")
    print("2. Add Quiz")
    print("3. Quiz List")
    print("4. Check Score")
    print("5. Exit")
    print("=" * 40)


def get_number(prompt, min_value, max_value):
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


def get_text(prompt):
    while True:
        text = input(prompt).strip()

        if text == "":
            print("Input tidak boleh kosong. Silakan isi lagi.")
            continue

        return text


def play_quiz(quizzes):
    if len(quizzes) == 0:
        print("Belum ada kuis. Tambahkan kuis terlebih dahulu.")
        return None

    correct_count = 0
    total = len(quizzes)

    for number, quiz in enumerate(quizzes, start=1):
        quiz.display(number)
        user_answer = get_number("Jawaban (1-4): ", 1, 4)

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

    return score


def add_quiz(quizzes):
    print("\n=== Tambah Kuis Baru ===")
    question = get_text("Pertanyaan: ")

    choices = []
    for i in range(1, 5):
        choice = get_text(f"Pilihan {i}: ")
        choices.append(choice)

    answer = get_number("Nomor jawaban yang benar (1-4): ", 1, 4)

    new_quiz = Quiz(question, choices, answer)
    quizzes.append(new_quiz)

    print(f"✅ Kuis berhasil ditambahkan! Total kuis sekarang: {len(quizzes)}")


def show_quiz_list(quizzes):
    if len(quizzes) == 0:
        print("Belum ada kuis yang tersimpan.")
        return

    print("\n=== Daftar Kuis ===")
    for number, quiz in enumerate(quizzes, start=1):
        print(f"{number}. {quiz.question}")
    print(f"\nTotal: {len(quizzes)} kuis")


def update_best_score(score, best_score):
    if score is None:
        return best_score

    if best_score is None or score > best_score:
        print(f"🏆 Selamat! Skor terbaik baru: {score}")
        return score

    return best_score


def show_best_score(best_score):
    if best_score is None:
        print("Belum ada skor. Mainkan kuis terlebih dahulu.")
    else:
        print(f"🏆 Skor terbaik Anda: {best_score}")


def main():
    quizzes = get_default_quizzes()
    best_score = None

    try:
        while True:
            show_menu()
            choice = get_number("Pilih: ", 1, 5)

            if choice == 1:
                score = play_quiz(quizzes)
                best_score = update_best_score(score, best_score)
            elif choice == 2:
                add_quiz(quizzes)
            elif choice == 3:
                show_quiz_list(quizzes)
            elif choice == 4:
                show_best_score(best_score)
            else:
                print("Terima kasih sudah bermain. Sampai jumpa!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan. Sampai jumpa!")


if __name__ == "__main__":
    main()