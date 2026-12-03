def show_menu():
    print("=" * 40)
    print(" Quiz Liburan Alternatif Indonesia")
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


def main():
    try:
        while True:
            show_menu()
            choice = get_number("Pilih: ", 1, 5)

            if choice == 1:
                print("Fitur Play Quiz belum tersedia.")
            elif choice == 2:
                print("Fitur Add Quiz belum tersedia.")
            elif choice == 3:
                print("Fitur Quiz List belum tersedia.")
            elif choice == 4:
                print("Fitur Check Score belum tersedia.")
            else:
                print("Terima kasih sudah bermain. Sampai jumpa!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan. Sampai jumpa!")


if __name__ == "__main__":
    main()