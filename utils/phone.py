def normalize_indonesian_phone(number: str) -> str:
    number = number.strip().replace(" ", "").replace("-", "")

    if number.startswith("+62"):
        number = "0" + number[3:]
    elif number.startswith("62"):
        number = "0" + number[2:]

    if not number.isdigit() or not number.startswith("08"):
        raise ValueError("Nomor harus diawali 08, 62, atau +62.")

    if not 10 <= len(number) <= 15:
        raise ValueError("Panjang nomor tidak valid.")

    return number
