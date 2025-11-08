from utils import count_vowel_consonant, word_frequency

def analyze_text(input_file="input.txt", output_file="report.txt"):
    with open(input_file, "r") as f:
        text = f.read()

    words = [w.strip(".,!?").lower() for w in text.split()]
    lines = text.strip().split("\n")
    num_lines = len(lines)
    num_words = len(words)
    freq = word_frequency(words)
    top5 = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:5]
    vowel, consonant = count_vowel_consonant(text)

    with open(output_file, "w") as f:
        f.write(f"Jumlah baris: {num_lines}\n")
        f.write(f"Jumlah kata: {num_words}\n")
        f.write("5 kata paling sering:\n")
        for w, c in top5:
            f.write(f"  {w}: {c}\n")
        f.write(f"Jumlah huruf vokal: {vowel}\n")
        f.write(f"Jumlah huruf konsonan: {consonant}\n\n")
        f.write("Grafik frekuensi kata:\n")
        for w, c in top5:
            f.write(f"{w:10} {'#'*c}\n")

if __name__ == "__main__":
    analyze_text()