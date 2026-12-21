import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from parser import parse_harga, parse_bulan, parse_baris
from pembersih import normalisasi_nama, bersihkan
from penyaring import filter_periode, filter_komoditas
from agregator import rata_rata_tahunan
from analisis import selisih, persen_perubahan, tentukan_tren, bandingkan_tahun, bandingkan_berurutan, urutkan_perubahan
from grafik import siapkan_data_tren, siapkan_data_peringkat

class TestSistem(unittest.TestCase):
    def test_parser(self):
        self.assertEqual(parse_harga("Rp12,32"), 12.32)
        self.assertIsNone(parse_harga("-"))
        self.assertEqual(parse_bulan("Maret"), 3)
        self.assertEqual(parse_baris("Beras Premium;2021;Januari;Rp12,32"), ("Beras Premium",2021,1,12.32))
        self.assertEqual(normalisasi_nama(" Beras Premium"), "Beras Premium")

    def test_filter(self):
        data = (("Beras Premium",2021,1,10.0), ("Beras Premium",2026,1,20.0))
        self.assertEqual(tuple(filter_periode(2021)(2025)(data)), data[:1])
        self.assertEqual(tuple(filter_komoditas("beras premium")(data)), data)

    def test_analisis(self):
        self.assertEqual(selisih(10,12), 2)
        self.assertEqual(persen_perubahan(10,12), 20)
        self.assertIsNone(persen_perubahan(0,5))
        self.assertEqual(tuple(map(tentukan_tren,(2,-1.5,0))), ("naik","turun","tetap"))
        data = (("Beras",2021,1,10.0),("Beras",2021,2,20.0),("Beras",2022,1,18.0))
        avg = rata_rata_tahunan(data)
        self.assertEqual(avg[0], ("Beras",2021,15.0,2))
        self.assertIsNone(bandingkan_tahun("Beras")(2021)(2025)(avg)[5])
        self.assertEqual(len(bandingkan_berurutan("Beras",(2021,2022,2023),avg)),2)
        self.assertEqual(rata_rata_tahunan(data),avg)
        self.assertEqual(siapkan_data_tren("Beras",avg)[1],(2021,2022))
        hasil, tidak = urutkan_perubahan(avg,2021,2022)
        self.assertEqual(siapkan_data_peringkat(hasil)[1],("Beras",))

if __name__ == "__main__":
    unittest.main()
