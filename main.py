import tkinter as tk
from tkinter import ttk
import teacher
import course
import Superuser
import klas
import student
import psycopg2
from tkinter import messagebox


def open_main():
    # Créer la fenêtre principale
    root = tk.Tk()
    root.geometry("1920x1080")
    root.title("School Management")
    root.tk.call("source", "azure.tcl")
    root.tk.call('set_theme', 'light')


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


    # Fonction pour ouvrir la fenêtre Student
    def open_student_window():
        student.create_main_window2()  # Crée et montre la fenêtre Student
        student.root.deiconify()  # Rendre la fenêtre Student visible
        print("")

    # Fonction pour ouvrir la fenêtre Teacher
    def open_teacher_window():
        teacher.create_window()  # Crée et montre la fenêtre Teacher
        teacher.root.deiconify()  # Rendre la fenêtre Teacher visible
        print("")

    def opencourse():
        course.createwindows()  # Crée et montre la fenêtre Course
        course.root.deiconify()
        print("")

    def superuser():
        Superuser.create_main_window()  # Crée et montre la fenêtre Superuser
        Superuser.root.deiconify()
        print("")

    def klasopen():
        klas.create_main_window1()  # Crée et montre la fenêtre Class
        klas.root.deiconify()
        print("")

        
    # Frame utilisateur avec les informations d'admin
    userframe = ttk.Frame(root, height=40)
    userframe.pack(fill="x", expand=False, pady=(0, 20))

    label1 = tk.Label(userframe, text="Administrator", font=("Gotham", 12), fg='black')
    label1.pack(side="top", anchor="e", padx=(10, 10), pady=(5, 0))

    label2 = tk.Label(userframe, text="name_admin", font=("Gotham", 8), fg='black')
    label2.pack(side="top", anchor="e", padx=(10, 10), pady=(0, 5))

    # Titre principal
    title_label = tk.Label(root, text="CONTROL CENTER", font=("Gotham", 52), fg='black')
    title_label.pack(pady=40)

    # Frame contenant les boutons
    button_frame = ttk.Frame(root)
    button_frame.pack(pady=20)

    # Boutons avec leurs actions
    student_button = ttk.Button(button_frame, text="STUDENT", width=25, command=open_student_window)
    student_button.grid(row=1, column=0, padx=20, pady=(20, 10), ipady=20, ipadx=20)

    teacher_button = ttk.Button(button_frame, text="TEACHER", width=25, command=open_teacher_window)
    teacher_button.grid(row=1, column=1, padx=20, pady=(20, 10), ipady=20, ipadx=20)

    course_button = ttk.Button(button_frame, text="COURSE", width=25, command=opencourse)
    course_button.grid(row=1, column=2, padx=20, pady=(20, 10), ipady=20, ipadx=20)

    super_user_button = ttk.Button(button_frame, text="ADD SUPER USER", width=25, command=superuser)
    super_user_button.grid(row=1, column=3, padx=20, pady=(20, 10), ipady=20, ipadx=20)

    class_button = ttk.Button(button_frame, text="CLASS", width=25, command=klasopen)
    class_button.grid(row=2, column=1, padx=20, pady=(20, 10), ipady=20, ipadx=20)



    close_app_button = ttk.Button(button_frame, text="CLOSE APP", width=25, command=root.quit)
    close_app_button.grid(row=2, column=2, padx=20, pady=(20, 10), ipady=20, ipadx=20)

    # Maximiser la fenêtre au démarrage
    root.state("zoomed")
    root.update()

    # Centrer la fenêtre à l'écran
    x_cordinate = int((root.winfo_screenwidth() / 2) - (root.winfo_width() / 2))
    y_cordinate = int((root.winfo_screenheight() / 2) - (root.winfo_height() / 2))
    root.geometry(f"+{x_cordinate}+{y_cordinate - 20}")

    # Masquer toutes les fenêtres secondaires au démarrage
    #student.root.withdraw()

    #Superuser.root.withdraw()
    #klas.root.withdraw()

    # Lancer l'application principale
    root.mainloop()
