def hitung_kembalian(total, bayar):
    if bayar < total:
        raise ValueError("Uang ga cukup")
    return bayar - total