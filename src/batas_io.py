def baca_baris(path):
    with open(path, encoding="utf-8-sig") as file:
        next(file, None)
        yield from file


def cetak(teks):
    print(teks)


def gambar_grafik(data, path, jenis):
    import matplotlib.pyplot as plt
    from pathlib import Path

    judul, label, nilai = data

    if not label:
        return

    Path(path).parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 5))

    if jenis == "garis":
        ax.plot(label, nilai, marker="o")
        ax.set_xlabel("Tahun")
        ax.set_ylabel("Harga (satuan dataset)")
        ax.set_xticks(label)

    else:
        ax.barh(label, nilai)
        ax.invert_yaxis()
        ax.set_xlabel("Perubahan harga (%)")

    ax.set_title(judul)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)