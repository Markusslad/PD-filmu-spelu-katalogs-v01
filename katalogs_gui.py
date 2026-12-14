# Filmu un spēļu katalogs v0.2 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox
import random

# Izveido sākotnējo sarakstu (list), kurā glabājas vārdnīcas (dictionaries) ar datiem
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# Funkcija, kas pārzīmē redzamo sarakstu ekrānā
def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for i, ieraksts in enumerate(katalogs):
        teksts = f"{i+1}. {ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10 ({ieraksts['statuss']}) - {ieraksts['zanrs']}"
        saraksta_logs.insert(tk.END, teksts)


# Funkcija jauna ieraksta pievienošanai
def pievienot_ierakstu():
  
    n = ievade_nosaukums.get().strip()
    t = mainigais_tips.get()
    z = ievade_zanrs.get().strip()
    s = mainigais_statuss.get()

    # 1. Pārbaudām vai nav nosaukuma vai žanrs tukš
    if not n or not z:
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši!")
        return

    # 2. Pārbaudā vai vērtējums ir vesels skaitlis
    try:
        v = int(ievade_vertejums.get().strip())
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim!")
        return

    # 3. Pārbaudām vērtējuma robežas (0 līdz 10
    if v < 0 or v > 10:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt no 0 līdz 10.")
        return

    # Pievienojam jauno ierakstu sarakstā
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    # Notīrām ievades laukus un atiestatām izvēlnei
    ievade_nosaukums.delete(0, tk.END)
    mainigais_tips.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    mainigais_statuss.set("Pabeigts")
    
    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", "Ieraksts pievienots!")

# Nejauši iesaka vienu ierakstu ar statusu "plānots"
def ieteikt_sovakar():
    planotie = []
    for ieraksts in katalogs:
        if ieraksts["statuss"] == "Plānots":
            planotie.append(ieraksts)
            
   # Pārbaud vai plānoto darbu saraksts nav tukšs
    if len(planotie) == 0:
        messagebox.showinfo("Ieteikums", "Sarakstā nav neviena plānota ieraksta!")
        return
        
    izvele = random.choice(planotie)
    messagebox.showinfo("Ko darīt šovakar?", f"Iesaku: {izvele['nosaukums']} ({izvele['tips']}, žanrs: {izvele['zanrs']})")

# Aprēķina kopējo ierakstu skaitu vidējo vērtējumu un labāko darbu
def paradit_statistiku():
    summa = 0
    skaits = 0
    maks_vertejums = -1
    labakais_nosaukums = ""
    
    for ieraksts in katalogs:
        # Ignorējam 0 plan,  lai nesamazinātu vidējo vērtējumu
        if ieraksts["vertejums"] > 0:
            summa += ieraksts["vertejums"]
            skaits += 1
            if ieraksts["vertejums"] > maks_vertejums:
                maks_vertejums = ieraksts["vertejums"]
                labakais_nosaukums = ieraksts["nosaukums"]
                
    # Robežgadījums pārbauda dalīšanu ar 0
    if skaits == 0:
        messagebox.showinfo("Statistika", f"Kopā ierakstu: {len(katalogs)}\nNav neviena novērtēta ieraksta.")
    else:
        videjais = round(summa / skaits, 2)
        teksts = (f"Kopā katalogā: {len(katalogs)} ieraksti\n"
                  f"Novērtēti: {skaits} ieraksti\n"
                  f"Vidējais vērtējums: {videjais}/10\n"
                  f"Augstākais vērtējums: {labakais_nosaukums} ({maks_vertejums}/10)")
        messagebox.showinfo("Kataloga statistika", teksts)

# Izdzēš sarakstā Listbox iezīmēto ierakstu
def dzest_ierakstu():
    iezimetie = saraksta_logs.curselection()
    
    # Robežgadījums sarakstā tukšs vai nekas nav iezīmēts
    if not iezimetie:
        messagebox.showwarning("Brīdinājums", "Lūdzu, vispirms iezīmē ierakstu sarakstā!")
        return
        
    indekss = iezimetie[0]
    dzestais_nosaukums = katalogs[indekss]["nosaukums"]
    
    del katalogs[indekss]
    atjaunot_sarakstu()
    messagebox.showinfo("Dzēsts", f"Ieraksts '{dzestais_nosaukums}' tika izdzēsts.")



# Galvenā loga iestatījumi un krāsas
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("480x580")
logs.configure(bg="#2b82da", padx=15, pady=10)

# Virsraksts un krasas
tk.Label(logs, text="Mans filmu un spēļu katalogs", font=("Arial", 14, "bold"), bg="#0ed197", fg="#63B82B").grid(row=0, column=0, columnspan=2, pady=10)

# Saraksta logs
saraksta_logs = tk.Listbox(logs, width=60, height=10, font=("Arial", 10))
saraksta_logs.grid(row=1, column=0, columnspan=2, pady=10)

# Nosaukums nospiezot run
tk.Label(logs, text="Nosaukums:", bg="#f0f4f8", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=5)
ievade_nosaukums = tk.Entry(logs, width=30)
ievade_nosaukums.grid(row=2, column=1, sticky="w", pady=5)

# Tips (OptionMenu izvēlne)
tk.Label(logs, text="Tips:", bg="#f0f4f8", font=("Arial", 10)).grid(row=3, column=0, sticky="w", pady=5)
mainigais_tips = tk.StringVar(logs)
mainigais_tips.set("Filma") # Noklusējuma vērtība
izvelne_tips = tk.OptionMenu(logs, mainigais_tips, "Filma", "Spēle")
izvelne_tips.config(width=24)
izvelne_tips.grid(row=3, column=1, sticky="w", pady=5)

# Žanrs lauks
tk.Label(logs, text="Žanrs:", bg="#f0f4f8", font=("Arial", 10)).grid(row=4, column=0, sticky="w", pady=5)
ievade_zanrs = tk.Entry(logs, width=30)
ievade_zanrs.grid(row=4, column=1, sticky="w", pady=5)

# Vērtējum lauks
tk.Label(logs, text="Vērtējums (0-10):", bg="#f0f4f8", font=("Arial", 10)).grid(row=5, column=0, sticky="w", pady=5)
ievade_vertejums = tk.Entry(logs, width=30)
ievade_vertejums.grid(row=5, column=1, sticky="w", pady=5)

# Statuss (OptionMenu izvēlne)
tk.Label(logs, text="Statuss:", bg="#f0f4f8", font=("Arial", 10)).grid(row=6, column=0, sticky="w", pady=5)
mainigais_statuss = tk.StringVar(logs)
mainigais_statuss.set("Pabeigts") # Noklusējuma vērtība
izvelne_statuss = tk.OptionMenu(logs, mainigais_statuss, "Pabeigts", "Plānots")
izvelne_statuss.config(width=24)
izvelne_statuss.grid(row=6, column=1, sticky="w", pady=5)

# Poga
poga_pievienot = tk.Button(logs, text="Pievienot ierakstu", command=pievienot_ierakstu, bg="#2b6cb0", fg="white", font=("Arial", 10, "bold"), padx=10, pady=5)
poga_pievienot.grid(row=7, column=0, columnspan=2, pady=15)


# Jaunās pogas v1.0 funkcijām
poga_ieteikt = tk.Button(logs, text="Ko skatīties / spēlēt?", command=ieteikt_sovakar, bg="#38a169", fg="white", font=("Arial", 9, "bold"), padx=8, pady=4)
poga_ieteikt.grid(row=8, column=0, pady=5)

poga_statistika = tk.Button(logs, text="Kataloga statistika", command=paradit_statistiku, bg="#319795", fg="white", font=("Arial", 9, "bold"), padx=8, pady=4)
poga_statistika.grid(row=8, column=1, pady=5)

poga_dzest = tk.Button(logs, text="Dzēst iezīmēto", command=dzest_ierakstu, bg="#e53e3e", fg="white", font=("Arial", 9, "bold"), padx=8, pady=4)
poga_dzest.grid(row=9, column=0, columnspan=2, pady=5)


atjaunot_sarakstu()
logs.mainloop()