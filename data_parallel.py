from multiprocessing import Pool

def hitung_kuadrat(angka):
    hasil = angka * angka
    return angka, hasil

if __name__ == "__main__":
    data = [2, 4, 6, 8, 10, 12, 14, 16]

    print("=== PROGRAM DATA PARALLELISM ===")
    print("Setiap proses menjalankan tugas yang sama")
    print("tetapi memproses data yang berbeda")
    print("")

    with Pool(processes=4) as pool:
        hasil_akhir = pool.map(hitung_kuadrat, data)

    print("Hasil akhir:")

    for angka, hasil in hasil_akhir:
        print("Angka", angka, "hasil kuadratnya adalah", hasil)