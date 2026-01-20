import book_transactions as book
import member_transactions as member
import json

def main_menu():
    print("\n" + "-"*50)
    print("\n--- HALK KUTUPHANEMIZE HOS GELDINIZ ---")
    print("1-UYELIK ISLEMLERI 1")
    print("2-KITAP ISLEMLERI 2")
    print("3-CIKIS 0")
    print("\n" + "-"*50)
    return input("Seçiminiz: ")

if __name__ == "__main__":
    while True:
        try:
            choice = main_menu()
        
            if choice == "1":
                member.member_menu() 
            elif choice == "2":
                book.book_menu()     
            elif choice == "0":
                print("İyi günler! / Tot ziens!")
                break
            else:
                print("Geçersiz seçim, lütfen tekrar deneyin.")
        
        except Exception as e:
            print(f"\n[Hata]: Bir sorun oluştu: {e}")
            
    