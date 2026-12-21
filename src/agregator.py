from functools import reduce

def rata_rata_tahunan(records):
    def tambah(acc, r):
        nama, tahun, bulan, harga = r
        key = (nama, tahun)
        total, jumlah = acc.get(key, (0, 0))
        return {**acc, key: (total + harga, jumlah + 1)}
    hasil = reduce(tambah, records, {})
    return tuple((nama, tahun, total/jumlah, jumlah)
                 for (nama, tahun), (total, jumlah) in sorted(hasil.items()))

def cari_rata_rata(nama):
    return lambda tahun: lambda data: next((r[2] for r in data if r[0].casefold() == nama.casefold() and r[1] == tahun), None)
