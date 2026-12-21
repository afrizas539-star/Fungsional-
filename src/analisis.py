from agregator import cari_rata_rata

def selisih(a, b):
    return None if a is None or b is None else b - a

def persen_perubahan(a, b):
    return None if a is None or b is None or a == 0 else (b-a)/a*100

def tentukan_tren(nilai):
    if nilai is None:
        return None
    return "naik" if nilai > 0 else "turun" if nilai < 0 else "tetap"

def bandingkan_tahun(nama):
    def awal(a):
        def akhir(b):
            def proses(data):
                cari = cari_rata_rata(nama)
                x, y = cari(a)(data), cari(b)(data)
                s = selisih(x, y)
                return (nama, a, b, x, y, s, persen_perubahan(x, y), tentukan_tren(s))
            return proses
        return akhir
    return awal

def bandingkan_berurutan(nama, tahun, data):
    if len(tahun) < 2:
        return ()
    return (bandingkan_tahun(nama)(tahun[0])(tahun[1])(data),) + bandingkan_berurutan(nama, tahun[1:], data)

def urutkan_perubahan(data, awal, akhir):
    nama = sorted({r[0] for r in data})
    hasil = tuple(bandingkan_tahun(n)(awal)(akhir)(data) for n in nama)
    valid = tuple(r for r in hasil if r[6] is not None)
    tidak = tuple(r for r in hasil if r[3] is None or r[4] is None)
    return tuple(sorted(valid, key=lambda r: r[6], reverse=True)), tidak
