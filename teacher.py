import psycopg2
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# Connexion à PostgreSQL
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

# Récupérer les enseignants
def fetch_teachers(connection):
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id_teacher, first_name, last_name FROM teacher")
        rows = cursor.fetchall()
        cursor.close()
        return rows
    except Exception as e:
        messagebox.showerror("Database Query Error", str(e))
        return []

# Récupérer les détails d'un enseignant
def fetch_teacher_details(connection, teacher_id):
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT address, phone_number, date_work FROM teacher WHERE id_teacher = %s", (teacher_id,))
        teacher_details = cursor.fetchone()
        cursor.close()
        return teacher_details
    except Exception as e:
        messagebox.showerror("Database Query Error", str(e))
        return None

# Récupérer les cours associés à un enseignant
def fetch_teacher_courses(connection, teacher_id):
    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT name_course 
            FROM course 
            WHERE teacher_id_teacher = %s
        """, (teacher_id,))
        courses = cursor.fetchall()
        cursor.close()
        return courses
    except Exception as e:
        messagebox.showerror("Database Query Error", str(e))
        return []

# Afficher les enseignants dans le Treeview
def display_teachers(treeview, teachers):
    for teacher in teachers:
        treeview.insert("", "end", text=teacher[1], values=(teacher[2], teacher[0]))

# Afficher les cours dans le Treeview des cours
def display_teacher_courses(treeview_class, courses):
    treeview_class.delete(*treeview_class.get_children())  # Effacer les éléments existants
    for course_info in courses:
        treeview_class.insert("", "end", text=course_info[0])  # Afficher le nom du cours

# Créer la fenêtre principale
def create_window():
    global connection
    connection = connect_db()
    
    root = tk.Tk()
    root.geometry("1300x700")
    root.tk.call("source", "azure.tcl")
    root.tk.call('set_theme', 'light')
    root.title("Teacher Management")

    # Configuration de la grille pour trois colonnes égales
    root.columnconfigure(0, weight=1, uniform="equal")
    root.columnconfigure(1, weight=1, uniform="equal")
    root.columnconfigure(2, weight=1, uniform="equal")
    root.rowconfigure(0, weight=1)

    # Les 3 frames
    frame_info = ttk.LabelFrame(root, text="Teacher Information", padding=(10, 10))
    frame_info.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    frame_info.columnconfigure(0, weight=1)

    frame_list = ttk.LabelFrame(root, text="List of Teachers", padding=(10, 10))
    frame_list.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
    frame_list.columnconfigure(0, weight=1)

    frame_class = ttk.LabelFrame(root, text="Course", padding=(10, 10))
    frame_class.grid(row=0, column=2, sticky="nsew", padx=10, pady=10)
    frame_class.columnconfigure(0, weight=1)

    # Entrées pour les informations de l'enseignant
    label_first_name = ttk.Label(frame_info, text="First Name:")
    label_first_name.grid(row=0, column=0, sticky="nsew")
    entry_first_name = ttk.Entry(frame_info)
    entry_first_name.grid(row=1, column=0, pady=(5, 10), sticky="ew")

    label_lastname = ttk.Label(frame_info, text="Last Name:")
    label_lastname.grid(row=2, column=0, sticky="nsew")
    entry_lastname = ttk.Entry(frame_info)
    entry_lastname.grid(row=3, column=0, pady=(5, 10), sticky="ew")

    label_address = ttk.Label(frame_info, text="Address:")
    label_address.grid(row=4, column=0, sticky="nsew")
    entry_address = ttk.Entry(frame_info)
    entry_address.grid(row=5, column=0, pady=(5, 10), sticky="ew")

    label_phone = ttk.Label(frame_info, text="Phone Number:")
    label_phone.grid(row=6, column=0, sticky="nsew")
    entry_phone = ttk.Entry(frame_info)
    entry_phone.grid(row=7, column=0, pady=(5, 10), sticky="ew")

    label_date_work = ttk.Label(frame_info, text="Enroll Date:")
    label_date_work.grid(row=8, column=0, sticky="nsew")
    entry_date_work = ttk.Entry(frame_info)
    entry_date_work.grid(row=9, column=0, pady=(5, 10), sticky="ew")

    # Mettre à jour les informations de l'enseignant
    def update_teacher_info():
        first_name = entry_first_name.get()
        last_name = entry_lastname.get()
        address = entry_address.get()
        phone_number = entry_phone.get()
        date_work = entry_date_work.get()
        
        selection_items = treeview.selection()
        if selection_items:
            teacher_id = treeview.item(selection_items)["values"][1]  # Récupérer l'ID de l'enseignant

            cursor = connection.cursor()
            try:
                # Définir la requête de mise à jour
                query = """
                UPDATE teacher 
                SET first_name = %s, 
                    last_name = %s, 
                    address = %s, 
                    phone_number = %s, 
                    date_work = %s
                WHERE id_teacher = %s
                """

                # Exécuter la requête
                cursor.execute(query, (first_name, last_name, address, phone_number, date_work, teacher_id))
                connection.commit()
                print("Teacher info updated successfully")

                # Mettre à jour l'affichage
                fetch_and_display_teachers()

            except Exception as e:
                print("Error updating teacher info:", e)
            finally:
                cursor.close()

    # Récupérer et afficher les enseignants
    def fetch_and_display_teachers():
        teachers = fetch_teachers(connection)
        treeview.delete(*treeview.get_children())  # Effacer les éléments existants
        display_teachers(treeview, teachers)

    # Lorsque l'enseignant est sélectionné
    def on_teacher_selected(event):
        selection_items = treeview.selection()
        if selection_items:
            item = treeview.item(selection_items)
            entry_first_name.delete(0, tk.END)
            entry_first_name.insert(0, item["text"])

            entry_lastname.delete(0, tk.END)
            entry_lastname.insert(0, item["values"][0])
            teacher_id = item["values"][1]  # Récupérer l'ID de l'enseignant

            # Récupérer les détails de l'enseignant
            teacher_details = fetch_teacher_details(connection, teacher_id)
            if teacher_details:
                entry_address.delete(0, tk.END)
                entry_address.insert(0, teacher_details[0])  # Adresse
                entry_phone.delete(0, tk.END)
                entry_phone.insert(0, teacher_details[1])  # Numéro de téléphone
                entry_date_work.delete(0, tk.END)
                entry_date_work.insert(0, teacher_details[2])  # Date d'inscription

            # Récupérer et afficher les cours de l'enseignant
            teacher_courses = fetch_teacher_courses(connection, teacher_id)
            display_teacher_courses(treeview_class, teacher_courses)

    def add_teacher():
        first_name = entry_first_name.get()
        last_name = entry_lastname.get()
        address = entry_address.get()
        phone_number = entry_phone.get()
        date_work = entry_date_work.get()

        if not first_name or not last_name:
            messagebox.showerror("Input Error", "First name and Last name are required.")
            return

        try:
            cursor = connection.cursor()
            # Insérer un nouvel enseignant dans la base de données
            query = """
            INSERT INTO teacher (first_name, last_name, address, phone_number, date_work)
            VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(query, (first_name, last_name, address, phone_number, date_work))
            connection.commit()
            cursor.close()
            print("Teacher added successfully.")

            # Réinitialiser les champs d'entrée après l'ajout
            entry_first_name.delete(0, tk.END)
            entry_lastname.delete(0, tk.END)
            entry_address.delete(0, tk.END)
            entry_phone.delete(0, tk.END)
            entry_date_work.delete(0, tk.END)

            # Mettre à jour l'affichage
            fetch_and_display_teachers()

        except Exception as e:
            messagebox.showerror("Add Error", f"Failed to add teacher: {e}")

    def delete_teacher():
        selection_items = treeview.selection()
        if not selection_items:
            messagebox.showerror("Selection Error", "Please select a teacher to delete.")
            return

        teacher_id = treeview.item(selection_items)["values"][1]  # Récupérer l'ID de l'enseignant
        try:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM teacher WHERE id_teacher = %s", (teacher_id,))
            connection.commit()
            cursor.close()
            print("Teacher deleted successfully.")

            # Mettre à jour l'affichage
            fetch_and_display_teachers()

        except Exception as e:
            messagebox.showerror("Delete Error", f"Failed to delete teacher: {e}")

    # Ajouter une ligne vide
    frame_info.rowconfigure(10, weight=1)

    # Boutons
    button_add = ttk.Button(frame_info, text="Add Teacher", command=add_teacher)
    button_add.grid(row=11, column=0, pady=(5, 10), sticky="ew")

    button_update = ttk.Button(frame_info, text="Update Teacher", command=update_teacher_info)
    button_update.grid(row=12, column=0, pady=(5, 10), sticky="ew")

    button_delete = ttk.Button(frame_info, text="Delete Teacher", style='Accent.TButton', command=delete_teacher)
    button_delete.grid(row=13, column=0, pady=(5, 10), sticky="ew")

    # Treeview pour les enseignants
    global treeview
    treeview = ttk.Treeview(frame_list, columns=("Last Name", "ID"), show="headings")
    treeview.heading("Last Name", text="Last Name")
    treeview.heading("ID", text="ID")
    treeview.bind("<<TreeviewSelect>>", on_teacher_selected)
    treeview.pack(expand=True, fill="both")

    fetch_and_display_teachers()

    # Treeview pour les cours
    global treeview_class
    treeview_class = ttk.Treeview(frame_class, show="tree")
    treeview_class.pack(expand=True, fill="both")
    
     # Center the window on the screen
    root.update()
    root.minsize(root.winfo_width(), root.winfo_height())
    x_cordinate = int((root.winfo_screenwidth() / 2) - (root.winfo_width() / 2))
    y_cordinate = int((root.winfo_screenheight() / 2) - (root.winfo_height() / 2))
    root.geometry(f"+{x_cordinate}+{y_cordinate}")
    root.mainloop()
   

if __name__ == "__main__":
    create_window()
