import json
import random
import string
import os

# Fayl nomi
FILE_NAME = 'passwords.json'

# Fayl mavjud bo'lmasa, bo'sh fayl yaratish
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, 'w') as file:
        json.dump({}, file)

# Parol qo'shish funksiyasi
def add_password():
    site = input("Sayt nomini kiriting: ")
    username = input("Login (foydalanuvchi nomi): ")
    password = input("Parol: ")
    
    with open(FILE_NAME, 'r') as file:
        data = json.load(file)

    data[site] = {'username': username, 'password': password}

    with open(FILE_NAME, 'w') as file:
        json.dump(data, file, indent=4)

    print("✅ Parol saqlandi.\n")

# Barcha parollarni ko'rish
def view_passwords():
    with open(FILE_NAME, 'r') as file:
        data = json.load(file)

    if not data:
        print("⚠️ Hech qanday parol topilmadi.\n")
        return

    for site, info in data.items():
        print(f"🌐 {site} | 👤 {info['username']} | 🔑 {info['password']}")
    print()

# Qidirish funksiyasi
def search_password():
    site = input("Qaysi saytni qidirasiz? ")
    with open(FILE_NAME, 'r') as file:
        data = json.load(file)

    if site in data:
        info = data[site]
        print(f"🔍 Topildi: 👤 {info['username']} | 🔑 {info['password']}\n")
    else:
        print("❌ Bunday sayt topilmadi.\n")

# Tasodifiy parol generator
def generate_password(length=12):
    all_chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(all_chars) for _ in range(length))
    print(f"🔐 Sizning kuchli parolingiz: {password}\n")

# Asosiy menyu
def main():
    while True:
        print("=== Shaxsiy Parol Manager ===")
        print("1. Parol qo‘shish")
        print("2. Barcha parollarni ko‘rish")
        print("3. Parol qidirish")
        print("4. Kuchli parol yaratish")
        print("5. Chiqish")

        choice = input("Tanlang (1-5): ")

        if choice == '1':
            add_password()
        elif choice == '2':
            view_passwords()
        elif choice == '3':
            search_password()
        elif choice == '4':
            generate_password()
        elif choice == '5':
            print("✅ Dasturdan chiqildi.")
            break
        else:
            print("❌ Noto‘g‘ri tanlov.\n")

# Dastur ishga tushishi
main()

