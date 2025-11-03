import tkinter as tk
from tkinter import messagebox   

top = tk.Tk()
top.title("Prediksi Prodi Pilihan")
top.geometry("800x600")

judul = tk.Label(top, text="Prediksi Prodi Pilihan")
judul.pack(pady=10)

for i in range(10):
    frame = tk.Frame(top)
    frame.pack(pady=5)

    L1 = tk.Label(frame, text=f"Nilai Matapelajaran {i+1}:")
    L1.pack(side=tk.LEFT)

    E1 = tk.Entry(frame, bd=5)
    E1.pack(side=tk.LEFT)

def hasil_prediksi():
    hasil_label.config(text="Prediksi Prodi Pilihan Anda: Teknologi Informasi")
    messagebox.showinfo("Hasil Prediksi", "Prediksi Prodi Pilihan Anda: Teknologi Informasi")

tombol = tk.Button(top, text="Hasil Prediksi", command=hasil_prediksi)
tombol.pack(pady=15)  

hasil_label = tk.Label(top, text="")
hasil_label.pack(pady=10)

top.mainloop()
