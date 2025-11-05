from pwn import *
import random
import hashlib

# === Konfigurasi ===
HOST = "10.132.72.120"
PORT = 9000
SECRET = "when_yah_genre_romance"

# Hitung seed
h = hashlib.sha256(SECRET.encode()).digest()
seed_int = int.from_bytes(h[:8], "big")
rnd = random.Random(seed_int)

# === Simulasikan 20 leak ===
i = 0
for _ in range(20):
    val = rnd.getrandbits(128) - (i * i)
    i += 1

# === Prediksi nilai saat pilih opsi 2 ===
final_val = rnd.getrandbits(128) - (i * i)
obfuscated_guess = final_val ^ 0xA5A5A5A5A5A5A5A5
guess_hex = hex(obfuscated_guess)[2:]

# === Interaksi dengan server ===
r = remote(HOST, PORT)

# Baca welcome
print(r.recvuntil(b">> ").decode())

# Leak 20 angka
for _ in range(20):
    r.sendline(b"1")
    response = r.recvuntil(b">> ").decode()
    # print(response)  # opsional: lihat leak
    if "tersisa: 0" in response:
        break

# Pilih opsi 2
r.sendline(b"2")

# Baca prompt tebak
r.recvuntil(b": ")

# Kirim jawaban
r.sendline(guess_hex.encode())

# Baca flag
response = r.recvall(timeout=2).decode()
print("\n=== FLAG ===")
print(response)

r.close()
