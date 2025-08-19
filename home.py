import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import psycopg2
from tkinter import messagebox
import main  # Assurez-vous d'importer le fichier main.py


# Fenetre d'information
root = tk.Tk()
root.title("")
root.geometry("700x500")
root.resizable(False, False)
root.tk.call("source", "azure.tcl")
root.tk.call('set_theme', 'light')

# Responsive
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)

# Connexion à la base de données
def connect_db():
    try:
        connection = psycopg2.connect(
            user="postgres",
            password="carlbredly",
            host="localhost",
            port="5432",
            database="school_db"
        )
        print("Connecté avec succès à la base de données")
        return connection
    except Exception as e:
        messagebox.showerror("Database Connection Error", str(e))
        return None

connection = connect_db()

# Fonction pour ouvrir la fenêtre principale
def open_main_window():
    root.destroy()  # Ferme la fenêtre de connexion
    main.open_main()  # Ouvre la fenêtre principale

# Vérification de l'authentification
def verify_login(user_type):
    login = login_entry.get() if user_type == 'admin' else login_entry_teacher.get()
    password = pass_entry.get() if user_type == 'admin' else pass_entry_teacher.get()

    cursor = connection.cursor()
    if user_type == 'admin':
        query = "SELECT * FROM admin WHERE login = %s AND password = %s"
    else:
        query = "SELECT * FROM teacher WHERE login = %s AND password = %s"

    cursor.execute(query, (login, password))
    result = cursor.fetchone()

    if result:
        print(f"{user_type.capitalize()} login and password are correct")
        open_main_window()  # Ouvre la fenêtre principale si l'authentification réussit
    else:
        print(f"{user_type.capitalize()} login or password is incorrect")
        style = ttk.Style()
        style.configure("Error.TLabel", foreground="red")  # Style avec texte rouge
        errolabel = ttk.Label(adm_labelframe, text="Login or password is invalid", style="Error.TLabel")
        errolabel.grid(row=5, column=0, sticky="we", padx=10, pady=(5, 10))

    cursor.close()

# Ajout d'image
image_path = "logo.jpg"  # Remplacez par le nom de votre image
image = Image.open(image_path)
image = image.resize((200, 200), Image.LANCZOS)  # Utilisez LANCZOS au lieu d'ANTIALIAS
photo = ImageTk.PhotoImage(image)

label_logo = ttk.Label(root, image=photo)
label_logo.grid(row=0, column=0, columnspan=2, pady=(5, 5))  # Spans deux colonnes

# Labelframe pour l'admin 
adm_labelframe = ttk.Labelframe(root, text=" Admin")
adm_labelframe.grid(row=1, column=0, sticky="nswe", padx=10, pady=15)

adm_labelframe.columnconfigure(0, weight=1)

loginlabel = ttk.Label(adm_labelframe, text="Login")
loginlabel.grid(row=0, column=0, sticky="we", padx=10, pady=(5, 5))

login_entry = ttk.Entry(adm_labelframe)
login_entry.grid(row=1, column=0, sticky="we", padx=10, pady=(5, 5))

passlabel = ttk.Label(adm_labelframe, text="Password")
passlabel.grid(row=3, column=0, sticky="we", padx=10, pady=(5, 5))

pass_entry = ttk.Entry(adm_labelframe, show='*')  # Masquer le mot de passe
pass_entry.grid(row=4, column=0, sticky="we", padx=10, pady=(5, 10))

admlog_but = ttk.Button(adm_labelframe, text="LOGIN", style='Accent.TButton', command=lambda: verify_login('admin'))
admlog_but.grid(row=6, column=0, sticky="we", padx=10, pady=(5, 10))

# Labelframe pour les enseignants 
teacher_labelframe = ttk.Labelframe(root, text=" Teacher")
teacher_labelframe.grid(row=1, column=1, sticky="nswe", padx=15, pady=15)

teacher_labelframe.columnconfigure(0, weight=1)

loginlabel_teacher = ttk.Label(teacher_labelframe, text="Login")
loginlabel_teacher.grid(row=0, column=0, sticky="we", padx=10, pady=(5, 5))

login_entry_teacher = ttk.Entry(teacher_labelframe)
login_entry_teacher.grid(row=1, column=0, sticky="we", padx=10, pady=(5, 5))

passlabel_teacher = ttk.Label(teacher_labelframe, text="Password")
passlabel_teacher.grid(row=3, column=0, sticky="we", padx=10, pady=(5, 5))

pass_entry_teacher = ttk.Entry(teacher_labelframe, show='*')  # Masquer le mot de passe
pass_entry_teacher.grid(row=4, column=0, sticky="we", padx=10, pady=(5, 10))

admlog_but_teacher = ttk.Button(teacher_labelframe, text="LOGIN", style='Accent.TButton', command=lambda: verify_login('teacher'))
admlog_but_teacher.grid(row=6, column=0, sticky="we", padx=10, pady=(5, 10))

# Vérifier le login et le mot de passe
root.update()
root.minsize(root.winfo_width(), root.winfo_height())
x_cordinate = int((root.winfo_screenwidth() / 2) - (root.winfo_width() / 2))
y_cordinate = int((root.winfo_screenheight() / 2) - (root.winfo_height() / 2))
root.geometry("+{}+{}".format(x_cordinate, y_cordinate - 20))

root.mainloop()
