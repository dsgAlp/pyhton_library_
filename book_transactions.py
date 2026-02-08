import json
import os
from pprint import pprint

FILE_NAME = "books.json"
#new    
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump([], f)

def load_books():
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)

def save_books(books):
    with open("books.json", "w", encoding="utf-8") as f:
        json.dump(books, f, indent=4, ensure_ascii=False)
        f.flush() 

def list_books():
    books = load_books()
    if not books:
        print("\nKütüphane şu an boş.")
        return

    
    print(f"\n{'Barkod':<10} | {'Kitap Adı':<20} | {'Yayınevi':<15} | {'Yazar':<15} | {'Dil':<8} | {'Fiyat':<8}")
    print("-" * 85)

    for b in books:
        print(f"{b.get('barkod', '-'):<10} | {b.get('kitap_adi', '-'):<20} | {b.get('yayin_evi', '-'):<15} | {b.get('yazar', '-'):<15} | {b.get('dil', '-'):<8} | {b.get('fiyat', '-'):<8}")


def add_book():
    books = load_books()
    
   
    barkod = input("Barkod: ").strip()
    

    if any(b.get('barkod') == barkod for b in books):
        print("Hata: Bu barkod numarası zaten kayıtlı!")
        return

    kitap_adi = input("Kitap Adı: ")
    yazar = input("Yazar: ")
    dil = input("Dil: ")
    fiyat = input("Fiyat: ")
    yayin_evi = input("Yayın Evi: ")

    books.append({
        "barkod": barkod,
        "kitap_adi": kitap_adi,
        "yazar": yazar,
        "dil": dil,
        "fiyat": fiyat,
        "yayin_evi": yayin_evi
    })
    
    save_books(books)
    print(f"'{kitap_adi}' (Barkod: {barkod}) başarıyla eklendi.")

def find_book():
    books = load_books()
    search_term = input("Aranacak Kitap Adı: ").strip().lower()
    
    found = False
    for b in books:
        if b['title'].strip().lower() == search_term:
            print(f"\nKitap Bulundu: {b['title']} | Yazar: {b['author']}")
            found = True
            break
            
    if not found:
        print("\nKitap bulunamadı! Lütfen tam adını doğru girdiğinizden emin olun.")

    author = input("Yazar Adı: ")
    year = int(input("Yayın Yılı: "))
    genre = input("Tür: ")
    title = input("Kitap Adı: ")
    books.append({"title": title, "author": author, "year": year, "genre": genre})
    save_books(books) 
    
    new_book = {
        "title": title,
        "author": author,
        "year": year,
        "genre": genre
    }
    
    books.append(new_book)
    save_books(books)
    print(f"'{title}' başarıyla kaydedildi.")

def delete_book():
    books = load_books()
    title = input("Silinecek Kitap Adı: ")
    new_books = [b for b in books if b['title'] != title]
    if len(books) == len(new_books):
        print("Kitap bulunamadı.")
    else:
        save_books(new_books)
        print("Kitap silindi.")

def search_book():
    books = load_books()
    query = input("Aranacak Kitap Adı veya Barkod: ").lower().strip()
    results = [b for b in books if query in b.get('kitap_adi', '').lower() or query == b.get('barkod', '')]

    if results:
        print("\n--- Arama Sonuçları ---")
        for b in results:
            print(f"Barkod: {b['barkod']} | Kitap: {b['kitap_adi']} | Yazar: {b['yazar']}")
    else:
        print("\nKitap bulunamadı.")

def book_menu():
    initialize_file()
    while True:
        print("\n" + "-"*50)
        
        print(f"{'KITAPLAR':<15} = 1")
        print(f"{'KITAP EKLEME':<15} = 2")  
        print(f"{'KITAP ARA':<15} = 3")
        print(f"{'KITAP SIL':<15} = 4          {'CIKIS':<5} = 0")
        print("-"*50)
        
        choice = input("Seçim: ")
        if choice == "1": list_books()   
        elif choice == "2": add_book()
        elif choice == "3": search_book()
        elif choice == "4": delete_book()
        elif choice == "0": break

