hp_prices =[['iPhone', 150000], ['Samsung', 120000], ['Vivo', 200000]]

def display_menu():
    print("\nMenu:")
    print("1.lihat seluruh data")
    
def lihat_data():
    print("\nData Harga HP:")
        
    if not hp_prices:
        print("Tidak ada data.")
        return
        
    for hp, harga in hp_prices:
         print(f"- {hp}: Rp{harga:,}")
         
    
def main():
    while True:
        display_menu()
        choice = input("Pilih menu (1-6): ")
            
        
        if choice == '1':
            lihat_data()
        elif choice == '6':
            print("Terima Kasih! Program selesai.")
            break
        else:
                print("pilihan tidak valid. Silahkan pilih lagi. ")
                
main()