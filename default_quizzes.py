from quiz import Quiz


def get_default_quizzes():
    return [
        Quiz(
            "Danau tiga warna Kelimutu terletak di provinsi mana?",
            ["NTB", "NTT", "Maluku", "Papua"],
            2,
        ),
        Quiz(
            "Nama 'Wakatobi' berasal dari singkatan empat pulau. "
            "Wakatobi berada di provinsi mana?",
            ["Sulawesi Tenggara", "Sulawesi Utara", "Maluku Utara", "Bali"],
            1,
        ),
        Quiz(
            "Titik Kilometer Nol Indonesia berada di pulau mana?",
            ["Pulau Rote", "Pulau Miangas", "Pulau Weh", "Pulau Bintan"],
            3,
        ),
        Quiz(
            "Danau Kakaban yang berisi ubur-ubur tidak menyengat "
            "berada di kawasan wisata mana?",
            ["Karimunjawa", "Raja Ampat", "Bunaken", "Kepulauan Derawan"],
            4,
        ),
        Quiz(
            "Tongkonan adalah rumah adat dari daerah wisata mana?",
            ["Tana Toraja", "Nias", "Wae Rebo", "Baduy"],
            1,
        ),
        Quiz(
            "Pantai Ngurbloat yang terkenal dengan pasir putih sehalus tepung "
            "berada di kepulauan mana?",
            ["Kepulauan Seribu", "Kepulauan Kei", "Kepulauan Togean", "Kepulauan Banda"],
            2,
        ),
        Quiz(
            "Bukit Wairinding yang padang savananya berubah warna "
            "sesuai musim berada di pulau mana?",
            ["Flores", "Lombok", "Sumba", "Alor"],
            3,
        ),
    ]


if __name__ == "__main__":
    quizzes = get_default_quizzes()
    print(f"Jumlah kuis bawaan: {len(quizzes)}")
    for number, quiz in enumerate(quizzes, start=1):
        quiz.display(number)
        print(f"  (Jawaban: {quiz.answer})")