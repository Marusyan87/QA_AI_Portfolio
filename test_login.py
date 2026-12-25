import pytest

def verifica_login(email, parola):
    if not email.strip() or not parola.strip():
        return "Date obligatorii"

    if "@" not in email or "." not in email.split("@")[-1]:
        return "Email invalid"

    if len(parola) < 8:
        return "Parola prea scurta"

    return "Date valide"


def test_login_date_valide():
    rezultat = verifica_login("marius@gmail.com", "Test12345")
    assert rezultat == "Date valide"
def test_login_email_cu_spatii():
    rezultat = verifica_login(" ", "Test12345")
    assert rezultat == "Date obligatorii"

def test_login_email_invalid():
    rezultat = verifica_login("mariusgmail.com", "Test12345")
    assert rezultat == "Email invalid"


def test_login_parola_scurta():
    rezultat = verifica_login("marius@gmail.com", "123")
    assert rezultat == "Parola prea scurta"


def test_login_campuri_goale():
    rezultat = verifica_login("", "")
    assert rezultat == "Date obligatorii"


def test_login_parola_de_7_caractere():
    rezultat = verifica_login("marius@gmail.com", "1234567")
    assert rezultat == "Parola prea scurta"

def test_login_parola_exact_8_caractere():
    rezultat = verifica_login("marius@gmail.com", "Abcd1234")
    assert rezultat == "Date valide"

@pytest.mark.parametrize("parola, rezultat_asteptat", [
    ("123", "Parola prea scurta"),
    ("1234567", "Parola prea scurta"),
    ("Abcd1234", "Date valide"),
    ("Abcd12345", "Date valide"),
    ("Test123456789", "Date valide")
])
def test_login_parole_multiple(parola, rezultat_asteptat):
    rezultat = verifica_login("marius@gmail.com", parola)
    assert rezultat == rezultat_asteptat

def test_login_parola_cu_spatii():
    rezultat = verifica_login("marius@gmail.com", " ")
    assert rezultat == "Date obligatorii"

def test_login_parola_exact_8_caractere():
    rezultat = verifica_login("marius@gmail.com", "Abcd1234")
    assert rezultat == "Date valide"