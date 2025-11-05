#!/usr/bin/env python3
import random
import sys
import time

FLAG = "SHIEET{even_a_billion_worlds_still_cant_keep_us_apart}"
MAX_LEAKS = 20 
WELCOME = """\
🌌 Selamat datang di "my kisah" 🌌
Di antara milyaran kemungkinan, Hanya ada 1 kemungkinan untuk kita bersama.
"""

rnd = None

i = 0

def read_line():
    return sys.stdin.readline().rstrip("\n")

def send(s):
    sys.stdout.write(s)
    sys.stdout.flush()

def obfuscate_number(x):
    return hex(x ^ 0xA5A5A5A5A5A5A5A5)[2:]

def main():
    global i, rnd
    if rnd is None:
        import hashlib
        secret_string = "when_yah_genre_romance"  
        h = hashlib.sha256(secret_string.encode()).digest()
        seed_int = int.from_bytes(h[:8], "big")
        rnd = random.Random(seed_int)

    send(WELCOME)
    start = time.time()

    while True:
        if time.time() - start > 180:
            send("\nWaktu habis. Takdir tak menunggu yang ragu-ragu.\n")
            return

        menu = f"""\nPilih menu:
1) Lihat angka random (tersisa: {MAX_LEAKS - i})
2) Tebak angka berikutnya
3) Exit
>> """
        send(menu)

        choice = read_line()
        if not choice:
            continue

        if choice.strip() == "1":
            if i >= MAX_LEAKS:
                send("\nKesempatanmu sudah habis. Takdir tertutup rapat.\n")
                return
            val = rnd.getrandbits(128) - (i * i)
            send(f"\nAngka: {obfuscate_number(val)}\n")
            i += 1

        elif choice.strip() == "2":
            send("\nSilakan tebak jawaban: ")
            try:
                jawaban_hex = read_line().strip()
                jawaban = int(jawaban_hex, 16) ^ 0xA5A5A5A5A5A5A5A5
            except:
                send("\nItu bukan angka valid. Hati ini tak cocok padamu.\n")
                return

            real = rnd.getrandbits(128) - (i * i)
            if jawaban == real:
                send(f"\n💖 Dari milyaran kemungkinan aku akan tetap memilihmu\nFlag: {FLAG}\n")
                return
            else:
                send("\n💔 Salah... rupanya kita tak ditakdirkan bersama.\n")
                send("Kadang jalan berpisah, meski seribu kemungkinan mencoba mengikat.\n")
                return

        elif choice.strip() == "3":
            send("\nGoodbye. Semoga takdirmu lebih baik di lain waktu.\n")
            return
        else:
            send("\nApa yang kau maksud? Hentikan kebingungan ini.\n")

if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
