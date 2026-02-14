import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json
from PIL import Image, ImageTk
from io import BytesIO

LARGEFONT = ("Verdana", 35)
class tkinterApp(tk.Tk):

    def __init__(self, *args, **kwargs):
        
        tk.Tk.__init__(self, *args, **kwargs)

        self.title("Kinophile")
        self.geometry("900x600")

        self.user_id = None
        self.odabrani_grad_id = None
        self.odabrano_kino_id = None

        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        for F in (Prijava, Registracija, Profil, OdabirGrada, OdabirKina, OdabirFilma, PosterBrowser, MovieSearch, Rezervacija, MojeRezervacije):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(Prijava)

    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()

        if hasattr(frame, "load"):
            self.after(20, frame.load)


class Prijava(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        ttk.Label(wrapper, text="Kinophile", font=LARGEFONT).pack(pady=20)

        btn_frame = tk.Frame(wrapper)
        btn_frame.pack(pady=10)

        ttk.Button(btn_frame, text="Prijava", width=20, command=lambda: controller.show_frame(Prijava)).grid(row=0, column=0, padx=10)
        ttk.Button(btn_frame, text="Registracija", width=20, command=lambda: controller.show_frame(Registracija)).grid(row=0, column=1, padx=10)

        tk.Label(wrapper, text="Korisničko ime:").pack(pady=5)
        username_entry = tk.Entry(wrapper, width=30)
        username_entry.pack()

        tk.Label(wrapper, text="Lozinka:").pack(pady=5)
        password_entry = tk.Entry(wrapper, show="*", width=30)
        password_entry.pack()

        def login():
            data = {
                "username": username_entry.get(),
                "password": password_entry.get()
            }
            try:
                r = requests.post("http://localhost:8001/login", json=data)
                if r.status_code in (200, 201):
                    body = r.json()
                    controller.user_id = body["id"]

                    grad_id = body.get("grad_id")

                    if grad_id is None:
                        controller.show_frame(OdabirGrada)
                    else:
                        controller.odabrani_grad_id = grad_id
                        controller.show_frame(Profil)
                else:
                    messagebox.showerror("Greška", "Neispravni podaci")
            except:
                messagebox.showerror("Greška", "Login servis nije dostupan")

        ttk.Button(wrapper, text="Prijavi se", width=25, command=login).pack(pady=20)



class Registracija(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        ttk.Label(wrapper, text="Registracija", font=LARGEFONT).pack(pady=20)

        btn_frame = tk.Frame(wrapper)
        btn_frame.pack(pady=10)

        ttk.Button(btn_frame, text="Prijava", width=20, command=lambda: controller.show_frame(Prijava)).grid(row=0, column=0, padx=10)
        ttk.Button(btn_frame, text="Registracija", width=20, command=lambda: controller.show_frame(Registracija)).grid(row=0, column=1, padx=10)

        fields = [
            ("Email:", "email"),
            ("Korisničko ime:", "username"),
            ("Lozinka:", "password"),
            ("Provjera lozinke:", "password_check")
        ]

        entries = {}

        for label, key in fields:
            tk.Label(wrapper, text=label).pack(pady=5)
            ent = tk.Entry(wrapper, width=30, show="*" if key in ("password", "password_check") else "")
            ent.pack()
            entries[key] = ent

        def register():
            if entries["password"].get() != entries["password_check"].get():
                messagebox.showerror("Greška", "Lozinke se ne podudaraju")
                return

            data = {
                "email": entries["email"].get(),
                "username": entries["username"].get(),
                "password": entries["password"].get()
            }

            try:
                r = requests.post("http://localhost:8001/signup", json=data)
                if r.status_code in (200, 201):
                    body = r.json()
                    controller.user_id = body["id"]
                    controller.show_frame(OdabirGrada)
                else:
                    messagebox.showerror("Greška", "Registracija nije uspjela")
            except:
                messagebox.showerror("Greška", "Servis nije dostupan")

        ttk.Button(wrapper, text="Registriraj se", width=25, command=register).pack(pady=20)



class Profil(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        ttk.Label(wrapper, text="Dobrodošli!", font=LARGEFONT).pack(pady=20)
        ttk.Button(wrapper, text="Odaberi kino", width=25, command=lambda: controller.show_frame(OdabirKina)).pack(pady=10)
        ttk.Button(wrapper, text="Odaberi film", width=25, command=lambda: controller.show_frame(MovieSearch)).pack(pady=10)
        ttk.Button(wrapper, text="Promijeni grad", width=25, command=lambda: controller.show_frame(OdabirGrada)).pack(pady=10)
        ttk.Button(wrapper, text="Moje rezervacije", width=25, command=lambda: controller.show_frame(MojeRezervacije)).pack(pady=10)
        ttk.Button(wrapper, text="Odjava", width=25, command=lambda: controller.show_frame(Prijava)).pack(pady=20)

class OdabirGrada(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        self.controller = controller

        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        ttk.Label(wrapper, text="Odaberite grad!", font=LARGEFONT).grid(row=0, column=1, padx=10, pady=10)

        self.combo = ttk.Combobox(wrapper)
        self.combo.grid(row=1, column=1, pady=10)

        def load_cities():
            try:
                r = requests.get("http://localhost:8002/gradovi")
                if r.status_code == 200:
                    gradovi = r.json()
                    self.combo["values"] = [f"{g['id']} - {g['naziv']}" for g in gradovi]
                else:
                    messagebox.showerror("Greška", "Ne mogu dohvatiti gradove")
            except:
                messagebox.showerror("Greška", "Servis gradova nije dostupan")

        load_cities()

        def next_step():
            if not self.combo.get():
                messagebox.showerror("Greška", "Odaberite grad")
                return

            grad_id = int(self.combo.get().split(" - ")[0])
            controller.odabrani_grad_id = grad_id

            try:
                r = requests.patch(
                    f"http://localhost:8001/promijeni_grad/{controller.user_id}",
                    params={"grad_id": grad_id}
                )
                if r.status_code != 200:
                    messagebox.showerror("Greška", "Ne mogu spremiti grad korisnika")
                    return
            except:
                messagebox.showerror("Greška", "Login servis nije dostupan")
                return

            controller.show_frame(Profil)

        tk.Button(wrapper, text="Dalje", width=20, command=next_step).grid(row=2, column=1, pady=10)
        tk.Button(wrapper, text="Natrag", width=20, command=lambda: controller.show_frame(Profil)).grid(row=3, column=1, pady=10)
        
class OdabirKina(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        ttk.Label(wrapper, text="Odaberite kino", font=LARGEFONT).grid(row=0, column=1, padx=10, pady=10)

        self.combo = ttk.Combobox(wrapper)
        self.combo.grid(row=1, column=1, pady=10)

        tk.Button(wrapper, text="Dalje", width=20, command=self.next_step).grid(row=3, column=1, pady=10)
        tk.Button(wrapper, text="Natrag", width=20, command=lambda: controller.show_frame(Profil)).grid(row=4, column=1, pady=10)

    def load(self):
        try:
            r = requests.get(f"http://localhost:8004/grad/{self.controller.odabrani_grad_id}/kina")
            if r.status_code == 200:
                kina = r.json()
                self.combo["values"] = [f"{k['id']} - {k['naziv']}" for k in kina]
            else:
                messagebox.showerror("Greška", "Ne mogu dohvatiti kina")
        except:
            messagebox.showerror("Greška", "Servis kina nije dostupan")

    def next_step(self):
        if not self.combo.get():
            messagebox.showerror("Greška", "Odaberite kino")
            return

        self.controller.odabrano_kino_id = int(self.combo.get().split(" - ")[0])
        self.controller.show_frame(PosterBrowser)
        
class OdabirFilma(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        ttk.Label(wrapper, text="Odaberite film", font=LARGEFONT).grid(row=0, column=1, padx=10, pady=10)

        self.combo = ttk.Combobox(wrapper)
        self.combo.grid(row=1, column=1, pady=10)

    def load(self):
        try:
            r = requests.get(f"http://localhost:8004/kina/{self.controller.odabrano_kino_id}/projekcije")
            if r.status_code == 200:
                projekcije = r.json()
                film_ids = list({p["film_id"] for p in projekcije})

                filmovi = []
                for fid in film_ids:
                    fr = requests.get(f"http://localhost:8003/filmovi/{fid}")
                    if fr.status_code == 200:
                        filmovi.append(fr.json())

                self.combo["values"] = [f"{f['id']} - {f['ime']}" for f in filmovi]
            else:
                messagebox.showerror("Greška", "Ne mogu dohvatiti projekcije")
        except:
            messagebox.showerror("Greška", "Servis nije dostupan")

class PosterBrowser(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        ttk.Label(self, text="Filmovi u odabranom kinu", font=LARGEFONT).pack(pady=20)

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(container, height=350)
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(container, orient="horizontal", command=self.canvas.xview)
        scrollbar.pack(side="bottom", fill="x")

        self.canvas.configure(xscrollcommand=scrollbar.set)

        self.inner_frame = tk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.inner_frame, anchor="nw")

        self.inner_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.images = []

        tk.Button(self, text="Natrag", command=lambda: controller.show_frame(Profil)).pack(pady=20)

    def load(self):
        self.after_idle(self._load_content)

    def _load_content(self):
        self.images.clear()
        kino_id = self.controller.odabrano_kino_id

        try:
            r = requests.get(f"http://localhost:8004/kina/{kino_id}/projekcije")
            if r.status_code != 200:
                messagebox.showerror("Greška", "Ne mogu dohvatiti projekcije")
                return
            projekcije = r.json()
        except:
            messagebox.showerror("Greška", "Servis projekcija nije dostupan")
            return

        film_ids = list({p["film_id"] for p in projekcije})

        for widget in self.inner_frame.winfo_children():
            widget.destroy()

        col = 0
        for fid in film_ids:
            try:
                fr = requests.get(f"http://localhost:8003/filmovi/{fid}")
                if fr.status_code != 200:
                    continue
                film = fr.json()
                print("POSTER URL:", film["poster"])
            except:
                continue

            card = tk.Frame(self.inner_frame, bd=2, relief="groove", padx=10, pady=10)
            card.grid(row=0, column=col, padx=15, pady=10)

            img = self._safe_load_image(film["poster"])
            photo = ImageTk.PhotoImage(img, master=self)

            self.images.append(photo)

            tk.Label(card, image=photo).pack()
            tk.Label(card, text=film["ime"], font=("Arial", 12, "bold")).pack(pady=5)
            tk.Label(card, text=f"PG {film['dobna_granica']}").pack()

            tk.Button(card, text="Rezervacija", command=lambda f=film: self.go_to_reservation(f)).pack(pady=10)

            col += 1
            
    def _safe_load_image(self, url):
        try:
            import urllib3
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
            response = requests.get(url, timeout=5, verify=False)
            response.raise_for_status()

            img = Image.open(BytesIO(response.content))
            img = img.resize((150, 220))
            return img
        except Exception as e:
            print("IMAGE LOAD ERROR:", e)
            return Image.new("RGB", (150, 220), color="gray")


    def go_to_reservation(self, film):
        kino_id = self.controller.odabrano_kino_id

        r = requests.get(f"http://localhost:8004/kina/{kino_id}/projekcije")
        if r.status_code != 200:
            messagebox.showerror("Greška", "Ne mogu dohvatiti projekcije")
            return

        projekcije = r.json()

        for p in projekcije:
            if p["film_id"] == film["id"]:
                rez_frame = self.controller.frames[Rezervacija]
                kino_frame = self.controller.frames[OdabirKina]
                kino_name = kino_frame.combo.get()
                success = rez_frame.load_reservation(film, {"id": kino_id, "naziv": kino_name}, p)
                if success:
                    self.controller.show_frame(Rezervacija)
                    return

        messagebox.showerror("Greška", "Nema projekcije za ovaj film u ovom kinu")


class MovieSearch(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        ttk.Label(wrapper, text="Pretraži film", font=LARGEFONT).grid(row=0, column=1, pady=20)

        tk.Label(wrapper, text="Upišite naziv filma:").grid(row=1, column=0, padx=10)
        self.search_var = tk.StringVar()
        self.search_entry = tk.Entry(wrapper, textvariable=self.search_var, width=40)
        self.search_entry.grid(row=1, column=1, padx=10)

        self.combo = ttk.Combobox(wrapper, width=40)
        self.combo.grid(row=2, column=1, pady=10)

        self.results_frame = tk.Frame(wrapper)
        self.results_frame.grid(row=4, column=0, columnspan=3, pady=20)

        tk.Button(wrapper, text="Prikaži rezultate", width=20, command=self.show_results).grid(row=3, column=1, pady=10)
        tk.Button(wrapper, text="Natrag", width=20, command=lambda: controller.show_frame(Profil)).grid(row=5, column=1, pady=20)

        self.search_var.trace("w", lambda *args: self.filter_movies())

    def load(self):
        self.after_idle(self._load_movies)

    def _load_movies(self):
        try:
            r = requests.get("http://localhost:8003/filmovi")
            if r.status_code != 200:
                messagebox.showerror("Greška", "Ne mogu dohvatiti filmove")
                return
            self.filmovi = r.json()
        except:
            messagebox.showerror("Greška", "Servis filmova nije dostupan")
            return

        self.combo["values"] = [f"{f['id']} - {f['ime']}" for f in self.filmovi]

    def filter_movies(self):
        if not hasattr(self, "filmovi"):
            return

        text = self.search_var.get().lower()

        filtered = [
            f"{f['id']} - {f['ime']}"
            for f in self.filmovi
            if text in f["ime"].lower()
        ]

        self.combo["values"] = filtered

    def show_results(self):
        for widget in self.results_frame.winfo_children():
            widget.destroy()

        if not self.combo.get():
            messagebox.showerror("Greška", "Odaberite film")
            return

        film_id = int(self.combo.get().split(" - ")[0])

        try:
            r = requests.get(f"http://localhost:8004/grad/{self.controller.odabrani_grad_id}/kina")
            if r.status_code != 200:
                messagebox.showerror("Greška", "Ne mogu dohvatiti kina")
                return
            kina = r.json()
        except:
            messagebox.showerror("Greška", "Servis kina nije dostupan")
            return

        row = 0
        for kino in kina:
            try:
                pr = requests.get(f"http://localhost:8004/kina/{kino['id']}/projekcije")
                if pr.status_code != 200:
                    continue
                projekcije = pr.json()
            except:
                continue

            times = [p for p in projekcije if p["film_id"] == film_id]

            if not times:
                continue

            card = tk.Frame(self.results_frame, bd=2, relief="groove", padx=10, pady=10)
            card.grid(row=row, column=0, pady=10, padx=10, sticky="w")

            tk.Label(card, text=kino["naziv"], font=("Arial", 14, "bold")).pack(anchor="w")

            for p in times:
                tk.Button(card, text=f"{p['vrijeme']}", command=lambda proj=p: self.go_to_reservation(proj)).pack(anchor="w", pady=2)

            row += 1

    def go_to_reservation(self, projekcija):
        film_id = projekcija["film_id"]
        fr = requests.get(f"http://localhost:8003/filmovi/{film_id}")
        film = fr.json()

        kino_id = projekcija["kino_id"]
        kr = requests.get(f"http://localhost:8004/kina/{kino_id}")
        kino = kr.json()

        rez_frame = self.controller.frames[Rezervacija]
        success = rez_frame.load_reservation(film, kino, projekcija)
        if success:
            self.controller.show_frame(Rezervacija)



class Rezervacija(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        ttk.Label(wrapper, text="Rezervacija", font=LARGEFONT).grid(row=0, column=1, pady=20)

        self.film_label = tk.Label(wrapper, text="", font=("Arial", 14))
        self.film_label.grid(row=1, column=1, pady=5)

        self.kino_label = tk.Label(wrapper, text="", font=("Arial", 12))
        self.kino_label.grid(row=2, column=1, pady=5)

        self.time_label = tk.Label(wrapper, text="", font=("Arial", 12))
        self.time_label.grid(row=3, column=1, pady=5)

        self.available_label = tk.Label(wrapper, text="", font=("Arial", 12))
        self.available_label.grid(row=4, column=1, pady=5)

        self.seat_frame = tk.Frame(wrapper)
        self.seat_frame.grid(row=5, column=0, columnspan=3, pady=10)

        tk.Button(wrapper, text="Rezerviraj", width=20,command=self.make_reservation).grid(row=6, column=1, pady=20)
        tk.Button(wrapper, text="Natrag", width=20, command=lambda: controller.show_frame(Profil)).grid(row=7, column=1, pady=10)

        self.current_projection = None
        self.current_film = None
        self.current_kino = None

        self.seat_buttons = {}
        self.selected_seats = set()
        self.taken_seats = set()
        self.all_seats = []

    def update_available_count(self):
        free_count = len(self.all_seats) - len(self.taken_seats) - len(self.selected_seats)
        self.available_label.config(text=f"Slobodna sjedala: {free_count}")

    def load_reservation(self, film, kino, projekcija):
        self.current_projection = projekcija
        self.current_film = film
        self.current_kino = kino

        self.film_label.config(text=f"Film: {film['ime']}")
        self.kino_label.config(text=f"Kino: {kino['naziv']}")
        self.time_label.config(text=f"Vrijeme: {projekcija['vrijeme']}")

        for w in self.seat_frame.winfo_children():
            w.destroy()

        self.seat_buttons.clear()
        self.selected_seats.clear()
        self.taken_seats.clear()
        self.all_seats = []

        try:
            pr = requests.get(f"http://localhost:8004/projekcije/{projekcija['id']}")
            if pr.status_code != 200:
                messagebox.showerror("Greška", "Ne mogu dohvatiti projekciju")
                return 
            proj_full = pr.json()
        except:
            messagebox.showerror("Greška", "Servis projekcija nije dostupan")
            return 

        self.taken_seats = set(proj_full.get("zauzeta_sjedala", []))

        kino_id = proj_full["kino_id"]
        dvorana_id = proj_full["dvorana_id"]

        try:
            r = requests.get(f"http://localhost:8004/kina/{kino_id}/dvorane")
            if r.status_code != 200:
                messagebox.showerror("Greška", "Ne mogu dohvatiti dvorane")
                return 
            dvorane = r.json()
        except:
            messagebox.showerror("Greška", "Servis dvorana nije dostupan")
            return 

        dvorana = next((d for d in dvorane if d["id"] == dvorana_id), None)
        if not dvorana:
            messagebox.showerror("Greška", "Dvorana nije pronađena")
            return 

        self.all_seats = dvorana.get("sjedala", [])

        def seat_sort_key(s):
            row = s[0]
            try:
                num = int(s[1:])
            except:
                num = 0
            return (row, num)

        self.all_seats.sort(key=seat_sort_key)

        seats_per_row = 10
        row_index = 0
        col_index = 0

        for seat in self.all_seats:
            btn = tk.Button(
                self.seat_frame,
                text=seat,
                width=4,
                command=lambda s=seat: self.toggle_seat(s)
            )

            if seat in self.taken_seats:
                btn.config(bg="red", state="disabled")
            else:
                btn.config(bg="lightgreen")

            btn.grid(row=row_index, column=col_index, padx=2, pady=2)
            self.seat_buttons[seat] = btn

            col_index += 1
            if col_index >= seats_per_row:
                row_index += 1
                col_index = 0

        self.update_available_count()
        return True

    def toggle_seat(self, seat):
        if seat in self.taken_seats:
            return

        if seat in self.selected_seats:
            self.selected_seats.remove(seat)
            self.seat_buttons[seat].config(bg="lightgreen")
        else:
            self.selected_seats.add(seat)
            self.seat_buttons[seat].config(bg="deepskyblue")

        self.update_available_count()

    def make_reservation(self):
        if not self.selected_seats:
            messagebox.showerror("Greška", "Odaberite barem jedno sjedalo")
            return

        sjedala = sorted(list(self.selected_seats))

        data = {
            "korisnik_id": self.controller.user_id,
            "projekcija_id": self.current_projection["id"],
            "sjedala": sjedala
        }

        try:
            r = requests.post("http://localhost:8005/rezervacije", json=data)

            if r.status_code == 200:
                messagebox.showinfo("Uspjeh", "Rezervacija uspješna!")

                for seat in self.selected_seats:
                    self.taken_seats.add(seat)
                    self.seat_buttons[seat].config(bg="red", state="disabled")

                self.selected_seats.clear()
                self.update_available_count()

            else:
                try:
                    detail = r.json().get("detail", "Neuspješna rezervacija")
                except:
                    detail = "Neuspješna rezervacija"
                messagebox.showerror("Greška", detail)

        except:
            messagebox.showerror("Greška", "Servis rezervacija nije dostupan")


class MojeRezervacije(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        wrapper = tk.Frame(self)
        wrapper.pack(expand=True, fill="both")

        top = tk.Frame(wrapper)
        top.pack(pady=10)

        tk.Button(top, text="⟵ Natrag", width=12, command=lambda: controller.show_frame(Profil)).pack(side="left", padx=20)

        ttk.Label(top, text="Moje rezervacije", font=LARGEFONT).pack()

        container = tk.Frame(wrapper)
        container.pack(expand=True, fill="both")

        self.canvas = tk.Canvas(container)
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.inner_frame = tk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.inner_frame, anchor="n")

        self.inner_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))


    def load(self):
        for widget in self.inner_frame.winfo_children():
            widget.destroy()

        user_id = self.controller.user_id

        try:
            r = requests.get(f"http://localhost:8005/rezervacije/korisnik/{user_id}")
            if r.status_code != 200:
                messagebox.showerror("Greška", "Ne mogu dohvatiti rezervacije")
                return
            rezervacije = r.json()
        except:
            messagebox.showerror("Greška", "Servis rezervacija nije dostupan")
            return

        if not rezervacije:
            tk.Label(self.inner_frame, text="Nemate rezervacija.", font=("Arial", 14)).pack(pady=20)
            return

        for rez in rezervacije:
            pr = requests.get(f"http://localhost:8004/projekcije/{rez['projekcija_id']}")
            if pr.status_code != 200:
                continue
            projekcija = pr.json()

            film = requests.get(f"http://localhost:8003/filmovi/{projekcija['film_id']}").json()
            kino = requests.get(f"http://localhost:8004/kina/{projekcija['kino_id']}").json()

            card = tk.Frame(self.inner_frame, bd=2, relief="groove", padx=10, pady=10)
            card.pack(pady=10, fill="x")

            tk.Label(card, text=f"🎬 {film['ime']}", font=("Arial", 14, "bold")).pack(anchor="w")
            tk.Label(card, text=f"🎦 Kino: {kino['naziv']}").pack(anchor="w")
            tk.Label(card, text=f"🕒 Vrijeme: {projekcija['vrijeme']}").pack(anchor="w")
            tk.Label(card, text=f"💺 Sjedala: {', '.join(rez['sjedala'])}").pack(anchor="w")

            if "vrijeme_rezervacije" in rez:
                tk.Label(card, text=f"📅 Datum: {rez['vrijeme_rezervacije']}").pack(anchor="w")


app = tkinterApp()
app.mainloop()
