class BaseAdapter:
    """Dasar adapter. Tidak melakukan koneksi ke layanan eksternal."""

    name = "Base"

    def run(self, phone: str) -> dict:
        return {
            "service": self.name,
            "phone": phone,
            "mode": "LOCAL MOCK",
            "status": "SIMULATED",
            "message": "Tidak ada request eksternal atau OTP yang dikirim.",
        }
