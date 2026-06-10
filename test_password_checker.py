from password_checker import password_strength


def test_weak_password():
    assert password_strength("abc") == "Weak"


def test_medium_password():
    assert password_strength("password123") == "Medium"


def test_strong_password():
    assert password_strength("Pass@123") == "Strong"
