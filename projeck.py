tugas = []

def tambah_tugas():
    t = input("Masukkan tugas: ")
    tugas.append(t)
    print("Tugas ditambahkan!")

def lihat_tugas():
    if len(tugas) == 0:
        print("Belum ada tugas")
    else:
        for i in range(len(tugas)):
            print(f"{i+1}. {tugas[i]}")

def hapus_tugas():
    lihat_tugas()
    no = int(input("Pilih nomor tugas yang mau dihapus: "))
    tugas.pop(no-1)
    print("Tugas dihapus!")

while True:
    print("\n=== TO DO LIST ===")
    print("1. Tambah")
    print("2. Lihat")
    print("3. Hapus")
    print("4. Keluar")

    pilih = input("Pilih: ")

    if pilih == "1":
        tambah_tugas()
    elif pilih == "2":
        lihat_tugas()
    elif pilih == "3":
        hapus_tugas()
    elif pilih == "4":
        break
    else:
        print("Pilihan salah!")