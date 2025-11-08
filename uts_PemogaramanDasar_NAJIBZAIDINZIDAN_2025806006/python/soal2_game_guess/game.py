# game.py
import random
from colorama import Fore, Style

# Konfigurasi level permainan
LEVELS = {
    1: {"min": 1, "max": 10, "attempts": 3, "multiplier": 50},
    2: {"min": 1, "max": 50, "attempts": 5, "multiplier": 20},
    3: {"min": 1, "max": 100, "attempts": 7, "multiplier": 10},
}

def pilih_level():
    """Meminta pemain memilih level permainan"""
    print(Fore.CYAN + "\nPilih Level Permainan:" + Style.RESET_ALL)
    print("1. Level 1 (1–10) – 3 percobaan")
    print("2. Level 2 (1–50) – 5 percobaan")
    print("3. Level 3 (1–100) – 7 percobaan")

    while True:
        try:
            level = int(input("Masukkan level (1/2/3): "))
            if level in LEVELS:
                return level
            print(Fore.YELLOW + "⚠️ Pilihan tidak valid!" + Style.RESET_ALL)
        except ValueError:
            print(Fore.YELLOW + "⚠️ Harus berupa angka 1, 2, atau 3!" + Style.RESET_ALL)


def mainkan_level(player, level):
    """Menjalankan 1 sesi permainan untuk satu pemain"""
    cfg = LEVELS[level]
    secret = random.randint(cfg["min"], cfg["max"])
    attempts_left = cfg["attempts"]

    print(Fore.MAGENTA + f"\n🎯 {player}, tebak angka antara {cfg['min']}–{cfg['max']}!" + Style.RESET_ALL)
    print(f"Kamu punya {attempts_left} percobaan.\n")

    while attempts_left > 0:
        try:
            guess = int(input("👉 Masukkan tebakan: "))
        except ValueError:
            print(Fore.YELLOW + "Input tidak valid! Masukkan angka." + Style.RESET_ALL)
            continue

        if guess < cfg["min"] or guess > cfg["max"]:
            print(Fore.YELLOW + "Tebakan di luar rentang angka!" + Style.RESET_ALL)
            continue

        if guess < secret:
            attempts_left -= 1
            print(Fore.BLUE + f"📉 Terlalu kecil! ({attempts_left} tersisa)" + Style.RESET_ALL)
        elif guess > secret:
            attempts_left -= 1
            print(Fore.BLUE + f"📈 Terlalu besar! ({attempts_left} tersisa)" + Style.RESET_ALL)
        else:
            score = attempts_left * cfg["multiplier"]
            print(Fore.GREEN + f"🎉 Benar! Angkanya {secret}. Kamu menang dengan {attempts_left} sisa percobaan.")
            print(f"🏆 Skor: {score} poin!" + Style.RESET_ALL)
            return score

    print(Fore.RED + f"💀 Kesempatan habis! Angka yang benar adalah {secret}." + Style.RESET_ALL)
    return 0
