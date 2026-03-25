import customtkinter as ctk
import sqlite3 

#Povezivanje sa bazom
konekcija = sqlite3.connect("semafor.db")
kursor = konekcija.cursor()

kursor.execute("""
    CREATE TABLE IF NOT EXISTS korisnici(
        id INTEGER PRIMARY KEY,
        ime TEXT,
        sifra TEXT              
    )
    """)

#Dodavanje test korisnika
kursor.execute("INSERT OR IGNORE INTO korisnici (id, ime ,sifra) VALUES (1, 'admin', '1234')")
konekcija.commit()

#Podesavanje izgleda
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#Pravljenje prozora
prozor = ctk.CTk()
prozor.title("Semafor V2")
prozor.geometry("400x500")

#Naslov
naslov = ctk.CTkLabel(prozor,text="Semafor V2",font=("Arial",32,"bold"))
naslov.pack(pady=40)

#Korisnicko ime
ime_labela = ctk.CTkLabel(prozor,text="Korisnicko ime:",font=("Arial",14))
ime_labela.pack(pady=5)

ime_unos = ctk.CTkEntry(prozor,width=250,height=40,placeholder_text="Unesite ime...")
ime_unos.pack(pady=5)

#Sifra
sifra_label = ctk.CTkLabel(prozor,text="Sifra:",font=("Arial",14))
sifra_label.pack(pady=5)

sifra_unos = ctk.CTkEntry(prozor,width=250,height=40,placeholder_text="Unesite sifru...",show="*")
sifra_unos.pack(pady=5)

#Funkcija za otvaranje semafora
def otvori_semafor():
    prozor.destroy()

    #otvaranje novog prozora
    semafor_prozor = ctk.CTk()
    semafor_prozor.title("Semafor V2")
    semafor_prozor.geometry("1200x700")
    semafor_prozor.update()

    dobrodosao = ctk.CTkLabel(semafor_prozor,text="Dobrodosao! semafor se ucitava...",font=("Arial",24,"bold"))
    dobrodosao.pack(pady=40)

    semafor_prozor.mainloop()

#Dugme za login
def login():
    ime = ime_unos.get()
    sifra = sifra_unos.get()
    print("Ime:",ime,"Sifra:",sifra)

    #Proveravamo da li korisnik postoji u bazi
    kursor.execute("SELECT * FROM korisnici WHERE ime = ? AND sifra = ?",(ime,sifra))
    korisnik = kursor.fetchall()

    if korisnik:
        poruka_label.configure(text="Uspesna prijava!",text_color="green")
        prozor.after(1000,otvori_semafor)
    else:
        poruka_label.configure(text="Pogresno ime ili sifra!",text_color="red")

login_dugme = ctk.CTkButton(prozor,text="Prijavite se",width=250,height=45,command=login)    
login_dugme.pack(pady=20)

#Poruka
poruka_label = ctk.CTkLabel(prozor,text="",font=("Arial",14))
poruka_label.pack(pady=10)

prozor.mainloop()