import tkinter as tk
from tkinter import ttk


# Créer la fenêtre principale
root = tk.Tk()
root.geometry("1920x1080")
root.title("School Management")
root.tk.call("source", "azure.tcl")
root.tk.call('set_theme', 'light')

# Fonction pour masquer tous les frames
def hide_all_frames():
    student_frame.pack_forget()
    teacher_frame.pack_forget()
    course_frame.pack_forget()
    superuser_frame.pack_forget()
    class_frame.pack_forget()

# Fonction pour afficher la frame Student
def open_student_window():
    hide_all_frames()
    student_frame.pack(fill="both", expand=1)

# Fonction pour afficher la frame Teacher
def open_teacher_window():
    hide_all_frames()
    teacher_frame.pack(fill="both", expand=1)

# Fonction pour afficher la frame Course
def open_course_window():
    hide_all_frames()
    course_frame.pack(fill="both", expand=1)

# Fonction pour afficher la frame Superuser
def open_superuser_window():
    hide_all_frames()
    superuser_frame.pack(fill="both", expand=1)

# Fonction pour afficher la frame Class
def open_class_window():
    hide_all_frames()
    class_frame.pack(fill="both", expand=1)

    
# Frame utilisateur avec les informations d'admin
userframe = ttk.Frame(root, height=40)
userframe.pack(fill="x", expand=False, pady=(0, 20))

label1 = tk.Label(userframe, text="Admin", font=("Gotham", 12), fg='black')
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

course_button = ttk.Button(button_frame, text="COURSE", width=25, command=open_course_window)
course_button.grid(row=1, column=2, padx=20, pady=(20, 10), ipady=20, ipadx=20)

super_user_button = ttk.Button(button_frame, text="ADD SUPER USER", width=25, command=open_superuser_window)
super_user_button.grid(row=1, column=3, padx=20, pady=(20, 10), ipady=20, ipadx=20)

class_button = ttk.Button(button_frame, text="CLASS", width=25, command=open_class_window)
class_button.grid(row=2, column=0, padx=20, pady=(20, 10), ipady=20, ipadx=20)

change_pass_button = ttk.Button(button_frame, text="CHANGE PASS", width=25)
change_pass_button.grid(row=2, column=1, padx=20, pady=(20, 10), ipady=20, ipadx=20)

close_app_button = ttk.Button(button_frame, text="CLOSE APP", width=25, command=root.quit)
close_app_button.grid(row=2, column=2, padx=20, pady=(20, 10), ipady=20, ipadx=20)

# Créer les Frames pour chaque section

# Frame Student
student_frame = ttk.Frame(root)
student_label = tk.Label(student_frame, text="This is the Student section", font=("Gotham", 24))
student_label.pack(pady=20)

# Frame Teacher
teacher_frame = ttk.Frame(root)
teacher_label = tk.Label(teacher_frame, text="This is the Teacher section", font=("Gotham", 24))
teacher_label.pack(pady=20)

# Frame Course
course_frame = ttk.Frame(root)
course_label = tk.Label(course_frame, text="This is the Course section", font=("Gotham", 24))
course_label.pack(pady=20)

# Frame Superuser
superuser_frame = ttk.Frame(root)
superuser_label = tk.Label(superuser_frame, text="This is the Superuser section", font=("Gotham", 24))
superuser_label.pack(pady=20)

# Frame Class
class_frame = ttk.Frame(root)
class_label = tk.Label(class_frame, text="This is the Class section", font=("Gotham", 24))
class_label.pack(pady=20)

# Masquer toutes les frames au démarrage
hide_all_frames()

# Maximiser la fenêtre au démarrage
root.state("zoomed")
root.update()

# Centrer la fenêtre à l'écran
x_cordinate = int((root.winfo_screenwidth() / 2) - (root.winfo_width() / 2))
y_cordinate = int((root.winfo_screenheight() / 2) - (root.winfo_height() / 2))
root.geometry(f"+{x_cordinate}+{y_cordinate - 20}")

# Lancer l'application principale
root.mainloop()
