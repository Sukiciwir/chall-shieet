import os
import sys
import time

class SimpleRansomwareDecryptor:
    def __init__(self):
        self.file_signature = b"ENCRYPTED_BY_SIGMA_v2"
        self.encrypted_ext = ".locked"
        self.xor_key = b'kapannikahkripto'
        
    def create_substitution_table(self):
        """Membuat tabel substitusi byte untuk enkripsi"""
        sub_table = bytearray(256)
        for i in range(256):
            sub_table[i] = (i * 17 + 53) % 256
        return bytes(sub_table)
    
    def create_reverse_substitution_table(self, sub_table):
        """Membuat tabel substitusi kebalikan untuk dekripsi"""
        reverse_table = bytearray(256)
        for i in range(256):
            reverse_table[sub_table[i]] = i
        return bytes(reverse_table)
    
    def xor_decrypt(self, data, key):
        """Layer 1: XOR decryption (sama dengan enkripsi)"""
        if isinstance(key, str):
            key = key.encode()
        elif isinstance(key, bytearray):
            key = bytes(key)

        key_len = len(key)
        if key_len == 0:
            raise ValueError("XOR key must not be empty")

        decrypted = bytearray()
        for i, byte in enumerate(data):
            decrypted.append(byte ^ key[i % key_len])
        return bytes(decrypted)
    
    def reverse_substitute_bytes(self, data, reverse_table):
        """Layer 2: Reverse substitusi byte"""
        substituted = bytearray()
        for byte in data:
            substituted.append(reverse_table[byte])
        return bytes(substituted)
    
    def decrypt_file(self, filename):
        try:
            if not filename.endswith(self.encrypted_ext):
                print(f"[-] Skip: {filename} (bukan file terenkripsi)")
                return False
            
            with open(filename, 'rb') as f:
                encrypted_data = f.read()
            
            if len(encrypted_data) == 0:
                return False
            
            # Verifikasi signature
            if not encrypted_data.startswith(self.file_signature):
                print(f"[-] File {filename} tidak memiliki signature yang valid")
                return False
            
            # Hapus signature dan ambil data terenkripsi
            encrypted_content = encrypted_data[len(self.file_signature):]
            
            if len(encrypted_content) == 0:
                return False
            
            # Buat tabel substitusi dan reverse-nya
            sub_table = self.create_substitution_table()
            reverse_table = self.create_reverse_substitution_table(sub_table)
            
            # Layer 2: Reverse substitusi (kebalikan dari enkripsi)
            layer1 = self.reverse_substitute_bytes(encrypted_content, reverse_table)
            
            # Layer 1: XOR decryption (sama dengan enkripsi)
            original_data = self.xor_decrypt(layer1, self.xor_key)
            
            # Buat nama file asli (hapus ekstensi .locked)
            original_filename = filename[:-len(self.encrypted_ext)]
            
            with open(original_filename, 'wb') as f:
                f.write(original_data)
            
            # Hapus file terenkripsi
            os.remove(filename)
            
            print(f"[+] Decrypted: {filename} -> {original_filename}")
            return True
            
        except Exception as e:
            print(f"[-] Error decrypting {filename}: {e}")
            return False

def scan_and_decrypt():
    decryptor = SimpleRansomwareDecryptor()
    
    encrypted_count = 0
    decrypted_count = 0
    
    # Scan semua file dengan ekstensi .locked
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith(decryptor.encrypted_ext):
                filepath = os.path.join(root, file)
                if decryptor.decrypt_file(filepath):
                    decrypted_count += 1
                encrypted_count += 1
    
    # Juga coba decrypt file penting yang mungkin terenkripsi
    important_files = ['list_undangan.txt.locked', 'penting.zip.locked']
    
    for file in important_files:
        if os.path.exists(file):
            if decryptor.decrypt_file(file):
                decrypted_count += 1
            encrypted_count += 1
    
    print(f"\n[!] Decryption complete: {decrypted_count}/{encrypted_count} files decrypted")
    
    # Hapus ransom note jika ada
    if os.path.exists("README.txt"):
        try:
            os.remove("README.txt")
            print("[+] Ransom note removed")
        except:
            print("[-] Could not remove ransom note")

if __name__ == "__main__":
    print("Initializing decryption system...")
    time.sleep(1)
    print("Scanning for encrypted files...")
    time.sleep(0.5)
    
    scan_and_decrypt()
