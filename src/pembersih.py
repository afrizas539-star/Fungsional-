def normalisasi_nama(nama):
    return " ".join(nama.split())

def bersihkan(records):
    valid = filter(lambda r: r is not None and r[0] and r[2] is not None and r[3] is not None, records)
    return map(lambda r: (normalisasi_nama(r[0]), r[1], r[2], r[3]), valid)
