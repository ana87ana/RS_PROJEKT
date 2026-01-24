import tkinter as tk
from tkinter import ttk
 

LARGEFONT =("Verdana", 35)
 
class tkinterApp(tk.Tk):
    
    def __init__(self, *args, **kwargs): 
        
        tk.Tk.__init__(self, *args, **kwargs)
        
        container = tk.Frame(self)  
        container.pack(side = "top", fill = "both", expand = True) 
 
        container.grid_rowconfigure(0, weight = 1)
        container.grid_columnconfigure(0, weight = 1)
 
        self.frames = {}  
 
        for F in (Prijava, Registracija
    , OdabirGrada
):
 
            frame = F(container, self)
            self.frames[F] = frame 
            frame.grid(row = 0, column = 0, sticky ="nsew")
 
        self.show_frame(Prijava)
 
    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()
 
 
class Prijava(tk.Frame):
    def __init__(self, parent, controller): 
        tk.Frame.__init__(self, parent)
        
        label = ttk.Label(self, text ="Kinophile", font = LARGEFONT)
        label.grid(row = 0, column = 1, padx = 10, pady = 10, columnspan=2) 
 
        button1 = ttk.Button(self, text ="Prijava", command = lambda : controller.show_frame(Prijava))
        button1.grid(row = 1, column = 0, padx = 10, pady = 10)
 
        button2 = ttk.Button(self, text ="Registracija", command = lambda : controller.show_frame(Registracija))
        button2.grid(row = 1, column = 2, padx = 10, pady = 10)
        
        #za prijavu
        login_label = tk.Label(self, text='Prijava')
        username_label = tk.Label(self, text='Korisničko ime: ')
        username_entry = tk.Entry(self)
        password_label = tk.Label(self, text='Lozinka: ')
        password_entry = tk.Entry(self)
        login_button = tk.Button(self, text="Prijavi se", command = lambda: controller.show_frame(OdabirGrada))
        
        login_label.grid(row=2, column=0, columnspan=2)
        username_label.grid(row = 3, column = 0)
        username_entry.grid(row = 3, column = 1)
        password_label.grid(row = 4, column = 0)
        password_entry.grid(row = 4, column = 1)
        login_button.grid(row = 5, column = 0, columnspan=2)
 
         
 

class Registracija(tk.Frame):
    
    def __init__(self, parent, controller):
        
        tk.Frame.__init__(self, parent)
        label = ttk.Label(self, text ="Registracija", font = LARGEFONT)
        label.grid(row = 0, column = 1, padx = 10, pady = 10)
 
        button1 = ttk.Button(self, text ="Prijava", command = lambda : controller.show_frame(Prijava))
        button1.grid(row = 1, column = 0, padx = 10, pady = 10)

        button2 = ttk.Button(self, text ="Registracija", command = lambda : controller.show_frame(Registracija))
        button2.grid(row = 1, column = 2, padx = 10, pady = 10)
        
        #za registraciju
        action_label = tk.Label(self, text='Registracija')
        email_label = tk.Label(self, text="Email: ")
        email_entry = tk.Entry(self)
        username_label = tk.Label(self, text='Korisničko ime: ')
        username_entry = tk.Entry(self)
        password_label = tk.Label(self, text='Lozinka: ')
        password_entry = tk.Entry(self)
        password_check_label = tk.Label(self, text='Provjera lozinke: ')
        password_check_entry = tk.Entry(self)
        login_button = tk.Button(self, text="Registriraj se", command = lambda: controller.show_frame(OdabirGrada))
        
        action_label.grid(row=2, column=0, columnspan=2)
        email_label.grid(row = 3, column = 0)
        email_entry.grid(row = 3, column = 1)
        username_label.grid(row = 4, column = 0)
        username_entry.grid(row = 4, column = 1)
        password_label.grid(row = 5, column = 0)
        password_entry.grid(row = 5, column = 1)
        password_check_label.grid(row = 6, column = 0)
        password_check_entry.grid(row = 6, column = 1)
        login_button.grid(row = 7, column = 0, columnspan=2)
 
 

class OdabirGrada(tk.Frame): 
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        
        gradovi = ["Pula", "Zagreb", "Osijek"]
        
        label = ttk.Label(self, text ="Odaberite grad!", font = LARGEFONT)
        label.grid(row = 0, column = 4, padx = 10, pady = 10)
 
        odabir = ttk.Combobox(self, text='Odabir', values=gradovi)
        odabir.grid(row=1, column=1)

class OdabirKina(tk.Frame): 
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        
class OdabirFilma(tk.Frame): 
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        
class Profil(tk.Frame): 
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        
class Novosti(tk.Frame): 
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
 
# Driver Code
app = tkinterApp()
app.mainloop()