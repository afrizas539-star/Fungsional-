import argparse
from parser import parse_baris
from pembersih import bersihkan
from penyaring import filter_periode, filter_komoditas
from agregator import rata_rata_tahunan
from analisis import bandingkan_tahun, bandingkan_berurutan, urutkan_perubahan
from laporan import susun_laporan, laporan_peringkat
from grafik import siapkan_data_tren, siapkan_data_peringkat
from batas_io import baca_baris, cetak, gambar_grafik
from pipeline import pipe

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--file", default="DATASET_HARGA_KEBUTUHAN_POKOK.csv")
    p.add_argument("--komoditas")
    p.add_argument("--awal", type=int, default=2021)
    p.add_argument("--akhir", type=int, default=2025)
    p.add_argument("--mode", choices=("bandingkan", "tren", "peringkat"), default="tren")
    p.add_argument("--grafik", action="store_true")
    a = p.parse_args()
    if not 2021 <= a.awal < a.akhir <= 2025:
        p.error("Gunakan 2021 <= awal < akhir <= 2025")
    if a.mode != "peringkat" and not a.komoditas:
        p.error("Masukkan --komoditas untuk mode tren atau bandingkan")
    try:
        records = bersihkan(map(parse_baris, baca_baris(a.file)))
        records = filter_periode(a.awal)(a.akhir)(records)
        if a.mode != "peringkat":
            records = filter_komoditas(a.komoditas)(records)
        data = rata_rata_tahunan(tuple(records))
    except OSError as e:
        cetak(f"Gagal membaca dataset: {e}")
        return
    if not data:
        cetak("Data tidak tersedia.")
        return
    if a.mode == "peringkat":
        hasil, tidak = urutkan_perubahan(data, a.awal, a.akhir)
        cetak(laporan_peringkat(hasil, tidak, a.awal, a.akhir))
        if a.grafik:
            gambar_grafik(siapkan_data_peringkat(hasil), "hasil/peringkat.png", "batang")
    else:
        total = bandingkan_tahun(a.komoditas)(a.awal)(a.akhir)(data)
        if a.mode == "tren":
            tahun = tuple(sorted({r[1] for r in data}))
            hasil = bandingkan_berurutan(a.komoditas, tahun, data)
        else:
            hasil = (total,)
        cetak(susun_laporan(a.komoditas, a.awal, a.akhir, hasil, total))
        if a.grafik:
            gambar_grafik(siapkan_data_tren(a.komoditas, data), "hasil/tren.png", "garis")

if __name__ == "__main__":
    main()
