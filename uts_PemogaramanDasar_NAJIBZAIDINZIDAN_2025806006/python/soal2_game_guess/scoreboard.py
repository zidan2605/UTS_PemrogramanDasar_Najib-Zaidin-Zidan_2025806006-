# scoreboard.py
import json
import os
from colorama import Fore, Style

FILE = "scores.json"

def load_scores():
    if not os.path.exists(FILE):
        return {}
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def save_scores(scores):
    try:
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(scores, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(Fore.RED + "❌ Gagal menyimpan skor:", e, Style.RESET_ALL)

def update_score(player, score):
    scores = load_scores()
    scores[player] = scores.get(player, 0) + score
    save_scores(scores)

def show_top5():
    scores = load_scores()
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:5]

    print(Fore.CYAN + "\n=== TOP 5 SCORE ===" + Style.RESET_ALL)
    if not sorted_scores:
        print("Belum ada data skor.")
        return

    for i, (name, pts) in enumerate(sorted_scores, start=1):
        print(f"{i}. {name} – {pts} pts")
