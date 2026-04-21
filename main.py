#!/usr/bin/env python3
import os

def clear_screen():
    os.system('clear')

def show_menu():
    clear_screen()
    print("=" * 30)
    print("          V PLAYER          ")
    print("=" * 30)
    print("1. Putar File Musik/Video")
    print("2. Putar Semua di Folder")
    print("3. Keluar")
    print("-" * 30)

def play_file():
    path = input("\nMasukkan lokasi file: ")
    if os.path.exists(path):
        print(f"\n▶️ Memutar: {os.path.basename(path)}")
        print("(Tekan Q untuk berhenti)")
        os.system(f'mpv "{path}"')
    else:
        print("\n❌ File tidak ditemukan!")

def play_folder():
    path = input("\nMasukkan lokasi folder: ")
    if os.path.isdir(path):
        print(f"\n▶️ Memutar semua file di: {path}")
        print("(Tekan Q untuk berhenti)")
        os.system(f'mpv --loop-playlist="{path}"/*')
    else:
        print("\n❌ Folder tidak ditemukan!")

# Program Utama
while True:
    show_menu()
    pilihan = input("\nPilih menu [1-3]: ")

    if pilihan == "1":
        play_file()
    elif pilihan == "2":
        play_folder()
    elif pilihan == "3":
        print("\n👋 Sampai jumpa!")
        break
    else:
        print("\n❌ Pilihan tidak valid!")
    
    input("\nTekan Enter untuk kembali ke menu...")
