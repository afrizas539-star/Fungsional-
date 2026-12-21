import csv

BULAN = (
    "januari", "februari", "maret", "april",
    "mei", "juni", "juli", "agustus",
    "september", "oktober", "november", "desember"
)


def parse_harga(teks):
    try:
        teks = teks.strip().removeprefix("Rp").strip()

        if "," in teks and len(teks.split(",")[-1]) == 3:
            teks = teks.replace(",", "")
        else:
            teks = teks.replace(",", ".")

        nilai = float(teks)

        return nilai if nilai >= 0 else None

    except (ValueError, AttributeError):
        return None


def parse_bulan(teks):
    try:
        return BULAN.index(teks.strip().lower()) + 1

    except ValueError:
        return None


def parse_baris(baris):
    try:
        pemisah = ";" if ";" in baris else ","

        bagian = next(csv.reader([baris], delimiter=pemisah))

        if len(bagian) != 4:
            return None

        nama, tahun, bulan, harga = bagian

        return (
            nama.strip(),
            int(tahun),
            parse_bulan(bulan),
            parse_harga(harga)
        )

    except (ValueError, csv.Error):
        return None