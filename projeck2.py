tugas = []

while True:
    print("\n1. Tambah Tugas")
    print("2. Lihat Tugas")
    print("3. Hapus Tugas")
    print("4. Keluar")

    pilih = input("Pilih: ")

    if pilih == "1":
        t = input("Masukkan tugas: ")
        tugas.append(t)

    elif pilih == "2":
        if len(tugas) == 0:
            print("Belum ada tugas")
        else:
            for i in range(len(tugas)):
                print(i+1, ".", tugas[i])

    elif pilih == "3":
        if len(tugas) == 0:
            print("Tidak ada tugas untuk dihapus")
        else:
            for i in range(len(tugas)):
                print(i+1, ".", tugas[i])

            no = int(input("Pilih nomor tugas: "))
            tugas.pop(no-1)
            print("Tugas berhasil dihapus")

    elif pilih == "4":
        break

    else:
        print("Pilihan salah")