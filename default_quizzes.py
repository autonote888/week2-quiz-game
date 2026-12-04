from quiz import Quiz


def get_default_quizzes():
    return [
        Quiz(
            "Bondowoso terkenal dengan makanan khas dari singkong yang difermentasi. "
            "Karena itu Bondowoso dijuluki kota apa?",
            ["Kota Apel", "Kota Tape", "Kota Reog", "Kota Batik"],
            2,
            "Makanan ini rasanya manis dan sedikit asam karena proses fermentasi.",
        ),
        Quiz(
            "Fenomena api biru (blue fire) bisa dilihat di kawah yang wilayahnya "
            "berbatasan antara Bondowoso dan Banyuwangi. Kawah apakah itu?",
            ["Kawah Putih", "Kawah Sikidang", "Kawah Ijen", "Kawah Bromo"],
            3,
            "Kawah ini juga terkenal dengan para penambang belerangnya.",
        ),
        Quiz(
            "Kawah Wurung di Bondowoso terkenal dengan pemandangan apa?",
            ["Padang savana berbukit hijau", "Danau air asam", "Pantai pasir hitam", "Hutan mangrove"],
            1,
            "Tempat ini cocok untuk berfoto dengan latar rumput yang luas.",
        ),
        Quiz(
            "Dalam bahasa Jawa, kata 'wurung' pada nama Kawah Wurung berarti apa?",
            ["Besar", "Panas", "Hijau", "Gagal / batal"],
            4,
            "Kawah ini dianggap 'tidak jadi' menjadi kawah sungguhan.",
        ),
        Quiz(
            "Bondowoso memiliki banyak peninggalan batu kuno seperti sarkofagus, "
            "dolmen, dan menhir. Peninggalan ini berasal dari zaman apa?",
            ["Zaman Kerajaan Majapahit", "Zaman Megalitikum", "Zaman Penjajahan Belanda", "Zaman Kerajaan Mataram"],
            2,
            "Nama zamannya berasal dari kata 'mega' (besar) dan 'lithos' (batu).",
        ),
        Quiz(
            "Monumen Gerbong Maut di Bondowoso dibangun untuk mengenang "
            "tragedi pemindahan tahanan pejuang dengan kereta pada tahun berapa?",
            ["1928", "1945", "1947", "1965"],
            3,
            "Peristiwanya terjadi dua tahun setelah proklamasi kemerdekaan.",
        ),
        Quiz(
            "Pemandian air panas alami di kawasan perkebunan kopi dataran tinggi Ijen, "
            "Bondowoso, bernama apa?",
            ["Blawan", "Cangar", "Guci", "Ciater"],
            1,
            "Namanya sama dengan nama perkebunan kopi di kawasan tersebut.",
        ),
        Quiz(
            "Bondowoso mempromosikan diri sebagai penghasil kopi arabika "
            "dengan julukan apa?",
            ["Kota Seribu Kopi", "Kopi Nusantara", "Tanah Kopi Jawa", "Bondowoso Republik Kopi"],
            4,
            "Julukannya memakai kata yang biasa dipakai untuk menyebut sebuah negara.",
        ),
    ]


if __name__ == "__main__":
    quizzes = get_default_quizzes()
    print(f"Jumlah kuis bawaan: {len(quizzes)}")
    for number, quiz in enumerate(quizzes, start=1):
        quiz.display(number)
        print(f"  (Jawaban: {quiz.answer} | Hint: {quiz.hint})")