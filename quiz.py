class Quiz:
    def __init__(self, question, choices, answer):
        self.question = question   # teks pertanyaan (str)
        self.choices = choices     # 4 pilihan jawaban (list berisi 4 str)
        self.answer = answer       # nomor jawaban benar, 1 sampai 4 (int)

    def display(self, number=None):
        if number is not None:
            print(f"\nSoal {number}. {self.question}")
        else:
            print(f"\n{self.question}")

        for i, choice in enumerate(self.choices, start=1):
            print(f"  {i}. {choice}")

    def is_correct(self, user_answer):
        return user_answer == self.answer

    def to_dict(self):
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }

    @classmethod
    def from_dict(cls, data):
        question = data["question"]
        choices = data["choices"]
        answer = data["answer"]

        if not isinstance(question, str) or question.strip() == "":
            raise ValueError("Pertanyaan tidak valid")
        if not isinstance(choices, list) or len(choices) != 4:
            raise ValueError("Pilihan harus berjumlah 4")
        if not isinstance(answer, int) or answer < 1 or answer > 4:
            raise ValueError("Jawaban harus angka 1 sampai 4")

        return cls(question, choices, answer)


if __name__ == "__main__":
    q = Quiz(
        "Danau tiga warna Kelimutu terletak di provinsi mana?",
        ["NTB", "NTT", "Maluku", "Papua"],
        2,
    )
    q.display(1)
    print(q.is_correct(2))   # harus True
    print(q.is_correct(1))   # harus False
    print(q.to_dict())