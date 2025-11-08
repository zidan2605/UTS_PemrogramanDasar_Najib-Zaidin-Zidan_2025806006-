# main.py
from colorama import init, Fore, Style
from game import pilih_level, mainkan_level
import scoreboard

init(autoreset=True)

def main():
    print(Fore.CYAN + "🎮 SELAMAT DATANG DI GAME TEBAK ANGKA MULTI-PLAYER 🎮" + Style.RESET_ALL)

    # Input jumlah pemain
    while True:
        try:
            jumlah = int(input("\nBerapa pemain (1 untuk single player)? "))
            if jumlah > 0:
                break
            print("Masukkan angka minimal 1.")
        except ValueError:
            print("⚠️ Harus berupa angka.")

    pemain_list = []
    for i in range(1, jumlah + 1):
        nama = input(f"Nama pemain {i}: ").strip()
        if not nama:
            nama = f"Pemain{i}"
        pemain_list.append(nama)

    # Mainkan untuk setiap pemain
    for nama in pemain_list:
        print(Fore.MAGENTA + f"\n=== Giliran {nama} ===" + Style.RESET_ALL)
        level = pilih_level()
        skor = mainkan_level(nama, level)
        scoreboard.update_score(nama, skor)
        print(Fore.GREEN + f"Total skor {nama} telah diperbarui!\n" + Style.RESET_ALL)

    # Tampilkan papan skor
    print(Fore.CYAN + "\n🎉 Permainan selesai!" + Style.RESET_ALL)
    scoreboard.show_top5()

if __name__ == "__main__":
    main()
