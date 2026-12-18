import os

ASAMALAR = [
    r"""
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|\  |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|\  |
      /    |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|\  |
      / \  |
           |
    =========
    """,
]

UZUVLAR = [
    "",
    "Kafa",
    "Gövde",
    "Sol kol",
    "Sağ kol",
    "Sol bacak",
    "Sağ bacak",
]

MAX_HATA = len(ASAMALAR) - 1


def ekran_temizle():
    os.system("cls" if os.name == "nt" else "clear")


def turkce_buyut(metin):
    return metin.replace("i", "İ").replace("ı", "I").upper()


def gizli_kelime_al():
    while True:
        ham = input("Gizli kelimeyi (veya cümleyi) girin: ").strip()
        kelime = turkce_buyut(ham)
        if not kelime:
            print("Boş bırakamazsınız, lütfen bir kelime girin.")
            continue
        if not any(ch.isalpha() for ch in kelime):
            print("Lütfen en az bir harf içeren bir kelime girin.")
            continue
        return kelime


def kelime_gorunumu(kelime, dogru_harfler):
    return " ".join(
        ch if (not ch.isalpha() or ch in dogru_harfler) else "_"
        for ch in kelime
    )


def durumu_goster(hata_sayisi, kelime, dogru_harfler, yanlis_tahminler):
    print(ASAMALAR[hata_sayisi])
    if yanlis_tahminler:
        print(
            "Yanlış tahminler ({}/{}): {}".format(
                hata_sayisi, MAX_HATA, ", ".join(yanlis_tahminler)
            )
        )
        print("Asılan uzuvlar: {}".format(", ".join(UZUVLAR[1 : hata_sayisi + 1])))
    else:
        print("Yanlış tahminler (0/{}): Henüz yok".format(MAX_HATA))
    print()
    print("Kelime: {}".format(kelime_gorunumu(kelime, dogru_harfler)))
    print()


def oyun_oyna():
    ekran_temizle()
    print("=== ADAM ASMACA ===\n")
    kelime = gizli_kelime_al()
    hedef_harfler = {ch for ch in kelime if ch.isalpha()}

    dogru_harfler = set()
    yanlis_tahminler = []
    hata_sayisi = 0
    bilgi_mesaji = ""

    while True:
        ekran_temizle()
        print("=== ADAM ASMACA ===")
        durumu_goster(hata_sayisi, kelime, dogru_harfler, yanlis_tahminler)

        if bilgi_mesaji:
            print(bilgi_mesaji + "\n")
            bilgi_mesaji = ""

        if hedef_harfler.issubset(dogru_harfler):
            print("Tebrikler, kazandınız! Kelime: {}".format(kelime))
            break

        if hata_sayisi >= MAX_HATA:
            print("Kaybettiniz! Doğru kelime: {}".format(kelime))
            break

        tahmin = turkce_buyut(input("Tahmininizi girin (harf veya tam kelime): ").strip())

        if not tahmin:
            bilgi_mesaji = "Lütfen boş bırakmadan bir harf veya kelime girin."
            continue

        if len(tahmin) == 1:
            if not tahmin.isalpha():
                bilgi_mesaji = "Lütfen geçerli bir harf girin."
                continue
            if tahmin in dogru_harfler or tahmin in yanlis_tahminler:
                bilgi_mesaji = "'{}' harfini zaten denediniz.".format(tahmin)
                continue
            if tahmin in hedef_harfler:
                dogru_harfler.add(tahmin)
                adet = kelime.count(tahmin)
                if adet > 1:
                    bilgi_mesaji = "Güzel! '{}' harfi kelimede {} kez var.".format(
                        tahmin, adet
                    )
                else:
                    bilgi_mesaji = "Güzel! '{}' harfi kelimede var.".format(tahmin)
            else:
                yanlis_tahminler.append(tahmin)
                hata_sayisi += 1
                uzuv = UZUVLAR[hata_sayisi]
                bilgi_mesaji = "Maalesef '{}' harfi kelimede yok. ({} asıldı!)".format(
                    tahmin, uzuv
                )
        else:
            if tahmin == kelime:
                dogru_harfler.update(hedef_harfler)
            elif tahmin in yanlis_tahminler:
                bilgi_mesaji = "'{}' tahminini zaten denediniz.".format(tahmin)
            else:
                yanlis_tahminler.append(tahmin)
                hata_sayisi += 1
                uzuv = UZUVLAR[hata_sayisi]
                bilgi_mesaji = "Maalesef '{}' doğru kelime değil. ({} asıldı!)".format(
                    tahmin, uzuv
                )


def main():
    while True:
        oyun_oyna()
        print()
        tekrar = turkce_buyut(input("Tekrar oynamak ister misiniz? (E/H): ").strip())
        if tekrar != "E":
            print("Oynadığınız için teşekkürler!")
            break


if __name__ == "__main__":
    main()
