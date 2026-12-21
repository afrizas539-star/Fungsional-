def siapkan_data_tren(nama, data):
    baris = sorted((r for r in data if r[0].casefold() == nama.casefold()), key=lambda r: r[1])
    return (nama, tuple(r[1] for r in baris), tuple(r[2] for r in baris))

def siapkan_data_peringkat(hasil, n=5):
    atas = hasil[:n]
    return ("Peringkat perubahan harga", tuple(r[0] for r in atas), tuple(r[6] for r in atas))
