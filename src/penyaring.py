def filter_periode(awal):
    return lambda akhir: lambda records: filter(lambda r: max(2021, awal) <= r[1] <= min(2025, akhir), records)

def filter_komoditas(nama):
    return lambda records: filter(lambda r: r[0].casefold() == nama.strip().casefold(), records)
