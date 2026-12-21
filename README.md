# Sistem Analisis Harga Kebutuhan Pokok

Letakkan DATASET_HARGA_KEBUTUHAN_POKOK.csv di folder ini. CSV dipisahkan titik koma, dengan header Komoditas;Tahun;Bulan;Harga dan harga dalam format Rp12,32. Nilai harga dipertahankan dalam satuan dataset.

Jalankan dari folder proyek:
```
pip install -r requirements.txt
python src/main.py --komoditas "Beras Premium" --awal 2021 --akhir 2025 --grafik
python src/main.py --mode bandingkan --komoditas "Beras Premium" --awal 2021 --akhir 2025
python src/main.py --mode peringkat --awal 2021 --akhir 2025 --grafik
python -m unittest discover -s tests
```
Grafik tersimpan di hasil/. Dataset asli tidak disertakan. Contoh angka dalam proposal tidak dijamin sama tanpa dataset asli. Untuk CSV di lokasi lain gunakan --file "path".
