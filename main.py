class Matritsa:
    def __init__(self, elementlar):
        if not elementlar or any(len(q) != len(elementlar[0]) for q in elementlar):
            raise ValueError("Noto'g'ri matritsa o'lchami.")
        self.elementlar = [list(q) for q in elementlar]
        self.qatorlar = len(self.elementlar)
        self.ustunlar = len(self.elementlar[0])

    def __str__(self):
        return "\n".join("[ " + " ".join(str(x) for x in q) + " ]" for q in self.elementlar)

    def __add__(self, boshqa):
        if not isinstance(boshqa, Matritsa) or (self.qatorlar, self.ustunlar) != (boshqa.qatorlar, boshqa.ustunlar):
            raise ValueError("Qo'shish uchun matritsalar o'lchami birxil bo'lishi kerak.")
        return Matritsa([
            [self.elementlar[i][j] + boshqa.elementlar[i][j] for j in range(self.ustunlar)]
            for i in range(self.qatorlar)
        ])

    def __mul__(self, boshqa):
        if isinstance(boshqa, (int, float)) and not isinstance(boshqa, bool):
            return Matritsa([[x * boshqa for x in q] for q in self.elementlar])
        if isinstance(boshqa, Matritsa):
            if self.ustunlar != boshqa.qatorlar:
                raise ValueError("Ko'paytirish uchun 1-matritsa ustuni 2-matritsa qatoriga teng bo'lishi kerak.")
            return Matritsa([
                [
                    sum(self.elementlar[i][k] * boshqa.elementlar[k][j] for k in range(self.ustunlar))
                    for j in range(boshqa.ustunlar)
                ]
                for i in range(boshqa.ustunlar)
            ])
        raise TypeError("Noto'g'ri ko'paytuvchi tur.")

    def __rmul__(self, son):
        return self.__mul__(son)


if __name__ == "__main__":
    A = Matritsa([[1, 2], [3, 4]])
    B = Matritsa([[5, 6], [7, 8]])

    print("A:\n", A, sep="")
    print("A + B:\n", A + B, sep="")
    print("A * 2:\n", A * 2, sep="")
    print("A * B:\n", A * B, sep="")
