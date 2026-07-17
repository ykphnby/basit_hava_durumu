import tkinter as tk
import requests

def getir():
    sehir = entry.get()

    url = f"https://wttr.in/{sehir}?format=3"

    try:
        sonuc = requests.get(url).text
        label.config(text=sonuc)
    except:
        label.config(text="Veri alınamadı.")

pencere = tk.Tk()
pencere.geometry("300x300")
pencere.title("Hava Durumu")


myLabel = tk.Label(text="Lütfen Şehri Giriniz")
myLabel.pack(pady=15)


entry = tk.Entry(pencere)
entry.pack(pady=10)

buton = tk.Button(pencere, text="Sorgula", command=getir)
buton.pack()

label = tk.Label(pencere, font=("Arial", 14))
label.pack(pady=20)

pencere.mainloop()