
def calculeaza_total(pret, cantitate):
    return pret * cantitate


def test_calcul_total_corect():
    rezultat = calculeaza_total(100, 2)

    assert rezultat == 200


def test_cantitate_zero():
    rezultat = calculeaza_total(100, 0)

    assert rezultat == 0
