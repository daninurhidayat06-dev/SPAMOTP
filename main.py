import sys

from utils.phone import normalize_indonesian_phone
from adapters import ADAPTERS


def main() -> None:
    print("=" * 58)
    print("       HTTP API ADAPTER LAB - MODULAR")
    print("=" * 58)
    print("6 adapter | local mock mode\n")

    raw_phone = input("Nomor uji Indonesia (contoh 081234567890): ").strip()

    try:
        phone = normalize_indonesian_phone(raw_phone)
    except ValueError as exc:
        print(f"[!] {exc}")
        sys.exit(1)

    print(f"\nNomor dinormalisasi: {phone}")
    print("\nMemulai pengujian adapter lokal...")

    for adapter in ADAPTERS:
        try:
            result = adapter.run(phone)
            print(f"\n[{adapter.name}]")
            for key, value in result.items():
                print(f"{key:10}: {value}")
        except Exception as exc:
            print(f"\n[{adapter.name}] Kesalahan: {exc}")

    print("\nSelesai. Mode lokal: tidak ada OTP dikirim dan tidak ada akun dibuat.")


if __name__ == "__main__":
    main()
