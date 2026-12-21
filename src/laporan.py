def format_angka(n):
    return "-" if n is None else f"{n:.2f}".replace(".", ",")


def susun_laporan(nama, awal, akhir, hasil, total):
    def baris(r):
        persen = "-" if r[6] is None else format_angka(r[6]) + "%"
        return f"{r[2]}  {format_angka(r[4])}  {format_angka(r[5])}  {persen}  {r[7] or '-'}"

    persen = "-" if total[6] is None else format_angka(total[6]) + "%"

    return "\n".join((
        f"PERBANDINGAN HARGA : {nama}",
        f"Periode : {awal} - {akhir}",
        "Satuan harga : sesuai dataset",
        "Tahun  Rata-rata  Selisih  Perubahan  Tren",
        f"{awal}  {format_angka(total[3])}  -  -  -",
        *map(baris, hasil),
        f"{awal} -> {akhir}: {format_angka(total[5])} ({persen}) {total[7] or '-'}"
    ))


def laporan_peringkat(hasil, tidak, awal, akhir):
    baris = tuple(
        f"{i}. {r[0]}  {format_angka(r[3])}  {format_angka(r[4])}  {format_angka(r[6])}%"
        for i, r in enumerate(hasil[:5], 1)
    )

    return "\n".join((
        f"PERINGKAT PERUBAHAN HARGA {awal} -> {akhir}",
        *baris,
        *map(lambda r: f"{r[0]}: data tidak tersedia", tidak)
    ))