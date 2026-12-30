class Contact:
    """A contact with a name, phone number and email."""

    def __init__(self, name, phone, email):
        if not name.strip():
            raise ValueError("name is empty")
        self._name = name
        self._phone = phone
        self._email = email

    @property
    def name(self):
        return self._name

    @property
    def phone(self):
        return self._phone

    @property
    def email(self):
        return self._email

    def __str__(self):
        return f"{self._name}: {self._phone}, {self._email}"

    def is_valid_phone(self):
        digits = self._phone.replace("+", "").replace(" ", "")
        return digits.isdigit() and len(digits) == 11
