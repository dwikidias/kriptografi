import base64
import tkinter as tk
from tkinter import messagebox

# =========================
# CAESAR
# =========================
def caesar_encrypt(text, key=3):
    return ''.join(chr((ord(c) + key) % 256) for c in text)

def caesar_decrypt(text, key=3):
    return ''.join(chr((ord(c) - key) % 256) for c in text)

# =========================
# RAIL FENCE
# =========================
def rail_fence_encrypt(text, key=3):
    rail = ['' for _ in range(key)]
    row, direction = 0, 1

    for char in text:
        rail[row] += char
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction

    return ''.join(rail)

def rail_fence_decrypt(cipher, key=3):
    pattern = [[] for _ in range(key)]
    row, direction = 0, 1

    for _ in cipher:
        pattern[row].append('*')
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction

    index = 0
    for i in range(key):
        for j in range(len(pattern[i])):
            pattern[i][j] = cipher[index]
            index += 1

    result = ""
    row, direction = 0, 1
    for _ in cipher:
        result += pattern[row].pop(0)
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction

    return result

# =========================
# ROTASI
# =========================
def rotate_left(text, key=3):
    return text[key:] + text[:key]

def rotate_right(text, key=3):
    return text[-key:] + text[:-key]

# =========================
# XOR
# =========================
def xor_process(text, key='K'):
    return ''.join(chr(ord(c) ^ ord(key)) for c in text)

# =========================
# ECB (TETAP)
# =========================
def ecb_encrypt(text):
    text = caesar_encrypt(text)
    text = rail_fence_encrypt(text)
    text = rotate_left(text)
    return text

def ecb_decrypt(text):
    text = rotate_right(text)
    text = rail_fence_decrypt(text)
    text = caesar_decrypt(text)
    return text

# =========================
# CBC (BASE64)
# =========================
def cbc_encrypt(text):
    text = xor_process(text)
    text = caesar_encrypt(text)
    text = rail_fence_encrypt(text)
    return base64.b64encode(text.encode()).decode()

def cbc_decrypt(text):
    try:
        text = base64.b64decode(text).decode()
    except:
        return "Error: Ciphertext tidak valid"

    text = rail_fence_decrypt(text)
    text = caesar_decrypt(text)
    text = xor_process(text)
    return text

# =========================
# PROSES
# =========================
def proses():
    teks = entry_text.get()
    mode = var_mode.get()
    aksi = var_aksi.get()

    if teks == "":
        messagebox.showwarning("Error", "Input tidak boleh kosong")
        return

    if aksi == "Enkripsi":
        hasil = ecb_encrypt(teks) if mode == "ECB" else cbc_encrypt(teks)
    else:
        hasil = ecb_decrypt(teks) if mode == "ECB" else cbc_decrypt(teks)

    text_hasil.delete("1.0", tk.END)
    text_hasil.insert(tk.END, hasil)

# =========================
# GUI
# =========================
root = tk.Tk()
root.title("Aplikasi Kriptografi")
root.geometry("500x350")

tk.Label(root, text="Masukkan Teks").pack()
entry_text = tk.Entry(root, width=50)
entry_text.pack(pady=5)

tk.Label(root, text="Mode").pack()
var_mode = tk.StringVar(value="ECB")
tk.OptionMenu(root, var_mode, "ECB", "CBC").pack()

tk.Label(root, text="Lakukan").pack()
var_aksi = tk.StringVar(value="Enkripsi")
tk.OptionMenu(root, var_aksi, "Enkripsi", "Dekripsi").pack()

tk.Button(root, text="Proses", command=proses).pack(pady=10)

tk.Label(root, text="Hasil").pack()

frame_hasil = tk.Frame(root)
frame_hasil.pack()

text_hasil = tk.Text(frame_hasil, width=60, height=6, wrap="word", font=("Consolas", 10))
text_hasil.pack(side=tk.LEFT)

scrollbar = tk.Scrollbar(frame_hasil, command=text_hasil.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text_hasil.config(yscrollcommand=scrollbar.set)

tk.Button(root, text="Keluar", command=root.quit).pack(pady=10)

root.mainloop()