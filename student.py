import tkinter as tk
from tkinter import ttk
import psycopg2
from tkinter import messagebox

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

def fetch_students(treeview):
    # Effacer le contenu actuel du Treeview
    for row in treeview.get_children():
        treeview.delete(row)

    connection = connect_db()
    if connection is None:
        return

    cursor = connection.cursor()
    try:
        # Requête pour récupérer les étudiants avec le nom de la classe
        cursor.execute("""
            SELECT student.id_student, student.first_name, student.last_name, class.name_class 
            FROM student 
            JOIN class ON student.class_id_class = class.id_class
        """)
        for row in cursor.fetchall():
            treeview.insert("", "end", iid=row[0], text=row[1], values=(row[2], row[3]))
    except Exception as e:
        messagebox.showerror("Error Fetching Students", str(e))
    finally:
        cursor.close()
        connection.close()



def fetch_classes():
    """Récupère la liste des classes depuis la base de données"""
    connection = connect_db()
    if connection is None:
        return []

    cursor = connection.cursor()
    try:
        cursor.execute("SELECT id_class, name_class FROM class")
        return cursor.fetchall()  # Renvoie la liste des classes (id, nom)
    except Exception as e:
        messagebox.showerror("Error Fetching Classes", str(e))
        return []
    finally:
        cursor.close()
        connection.close()

def on_treeview_select(event):
    """Remplit les champs avec les informations de l'étudiant sélectionné"""
    selected_item = treeview.focus()  # Récupère l'élément sélectionné
    if selected_item:
        student_id = treeview.item(selected_item)['values']  # Récupère les valeurs associées
        connection = connect_db()
        if connection is None:
            return
        
        cursor = connection.cursor()
        try:
            cursor.execute("""
                SELECT first_name, last_name, birth_day, address, phone, class_id_class
                FROM student WHERE id_student = %s
            """, (selected_item,))
            result = cursor.fetchone()

            # Remplir les champs
            entry_first_name.delete(0, tk.END)
            entry_first_name.insert(0, result[0])
            entry_last_name.delete(0, tk.END)
            entry_last_name.insert(0, result[1])
            entry_birthday.delete(0, tk.END)
            entry_birthday.insert(0, result[2])
            entry_address.delete(0, tk.END)
            entry_address.insert(0, result[3])
            entry_phone.delete(0, tk.END)
            entry_phone.insert(0, result[4])

            # Sélectionner la classe dans la combobox
            class_id = result[5]
            class_name = next((f"{id_class} - {name_class}" for id_class, name_class in classes if id_class == class_id), None)
            if class_name:
                class_combobox.set(class_name)
        
        except Exception as e:
            messagebox.showerror("Error Fetching Student Details", str(e))
        finally:
            cursor.close()
            connection.close()

def add_student():
    first_name = entry_first_name.get()
    last_name = entry_last_name.get()
    birth_day = entry_birthday.get()
    address = entry_address.get()
    phone = entry_phone.get()
    selected_class = class_combobox.get()

    if not selected_class:
        messagebox.showerror("Error", "Please select a class.")
        return

    class_id = selected_class.split(" - ")[0]
    teacher_id = 1  # Remplacez cela par l'ID de l'enseignant approprié

    connection = connect_db()
    if connection is None:
        return

    cursor = connection.cursor()
    try:
        cursor.execute("""
            INSERT INTO student (first_name, last_name, birth_day, address, phone, class_id_class, teacher_id_teacher)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (first_name, last_name, birth_day, address, phone, class_id, teacher_id))
        connection.commit()
        messagebox.showinfo("Success", "Student added successfully")
        fetch_students(treeview)
    except Exception as e:
        messagebox.showerror("Error Adding Student", str(e))
    finally:
        cursor.close()
        connection.close()
def update_student():
    selected_item = treeview.focus()
    if not selected_item:
        messagebox.showerror("Error", "Please select a student to update.")
        return

    first_name = entry_first_name.get()
    last_name = entry_last_name.get()
    birth_day = entry_birthday.get()
    address = entry_address.get()
    phone = entry_phone.get()
    selected_class = class_combobox.get()

    if not selected_class:
        messagebox.showerror("Error", "Please select a class.")
        return

    class_id = selected_class.split(" - ")[0]

    connection = connect_db()
    if connection is None:
        return

    cursor = connection.cursor()
    try:
        cursor.execute("""
            UPDATE student
            SET first_name = %s, last_name = %s, birth_day = %s, address = %s, phone = %s, class_id_class = %s
            WHERE id_student = %s
        """, (first_name, last_name, birth_day, address, phone, class_id, selected_item))
        connection.commit()
        messagebox.showinfo("Success", "Student updated successfully")
        fetch_students(treeview)
    except Exception as e:
        messagebox.showerror("Error Updating Student", str(e))
    finally:
        cursor.close()
        connection.close()

def delete_student():
    selected_item = treeview.focus()
    if not selected_item:
        messagebox.showerror("Error", "Please select a student to delete.")
        return

    connection = connect_db()
    if connection is None:
        return

    cursor = connection.cursor()
    try:
        cursor.execute("DELETE FROM student WHERE id_student = %s", (selected_item,))
        connection.commit()
        messagebox.showinfo("Success", "Student deleted successfully")
        fetch_students(treeview)
    except Exception as e:
        messagebox.showerror("Error Deleting Student", str(e))
    finally:
        cursor.close()
        connection.close()
def create_main_window2():
    root = tk.Tk()
    root.title("")
    root.geometry("1300x700")

    root.tk.call('source', 'azure.tcl')
    root.tk.call('set_theme', 'light')
    root.resizable(False, False)

    global entry_first_name, entry_last_name, entry_birthday, entry_address, entry_phone, class_combobox, treeview, classes
    connection = connect_db()

    root.columnconfigure(0, weight=1, uniform="equal")
    root.columnconfigure(1, weight=1, uniform="equal")
    root.columnconfigure(2, weight=1, uniform="equal")
    root.rowconfigure(0, weight=1)

    frame1 = ttk.Labelframe(root, text="Student Information", padding=(10, 10))
    frame1.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    frame2 = ttk.Labelframe(root, text="Student List", padding=(10, 10))
    frame2.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
    frame3 = ttk.Labelframe(root, text="Notes", padding=(10, 10))
    frame3.grid(row=0, column=2, sticky="nsew", padx=10, pady=10)

    scrollbar = ttk.Scrollbar(frame3)
    scrollbar.pack(side="right", fill="y")

    frame1.columnconfigure(0, weight=1)

    label_first_name = ttk.Label(frame1, text="First name:")
    label_first_name.grid(row=0, column=0, sticky="nsew")
    entry_first_name = ttk.Entry(frame1)
    entry_first_name.grid(row=1, column=0, pady=(5, 10), sticky="ew")

    label_last_name = ttk.Label(frame1, text="Last name:")
    label_last_name.grid(row=2, column=0, sticky="nsew")
    entry_last_name = ttk.Entry(frame1)
    entry_last_name.grid(row=3, column=0, pady=(5, 10), sticky="ew")

    label_birthday = ttk.Label(frame1, text="Birthday:")
    label_birthday.grid(row=4, column=0, sticky="nsew")
    entry_birthday = ttk.Entry(frame1)
    entry_birthday.grid(row=5, column=0, pady=(5, 10), sticky="ew")

    label_address = ttk.Label(frame1, text="Address:")
    label_address.grid(row=6, column=0, sticky="nsew")
    entry_address = ttk.Entry(frame1)
    entry_address.grid(row=7, column=0, pady=(5, 10), sticky="ew")

    label_phone = ttk.Label(frame1, text="Phone:")
    label_phone.grid(row=8, column=0, sticky="nsew")
    entry_phone = ttk.Entry(frame1)
    entry_phone.grid(row=9, column=0, pady=(5, 10), sticky="ew")

    label_class = ttk.Label(frame1, text="Class:")
    label_class.grid(row=10, column=0, sticky="nsew")
    class_combobox = ttk.Combobox(frame1, state="readonly")
    class_combobox.grid(row=11, column=0, pady=(5, 10), sticky="ew")

    classes = fetch_classes()
    class_combobox['values'] = [f"{id_class} - {name_class}" for id_class, name_class in classes]

    frame1.rowconfigure(12, weight=1)

    add_but = ttk.Button(frame1, text="Add Student", command=add_student)
    add_but.grid(row=13, column=0, sticky="w", pady=(5, 5))
    up_but = ttk.Button(frame1, text="Update", command= update_student)
    up_but.grid(row=13, column=0, sticky="e", pady=(5, 5))
    delete_but = ttk.Button(frame1, text="Delete", style='Accent.TButton', command=delete_student)
    delete_but.grid(row=14, column=0, sticky="we", pady=(5, 5))

    def clear():
        entry_first_name.delete(0, 'end')
        entry_last_name.delete(0, 'end')
        entry_birthday.delete(0, 'end')
        entry_address.delete(0, 'end')
        entry_phone.delete(0, 'end')
        class_combobox.set('')

    clear_but = ttk.Button(frame1, text="Clear", command=clear)
    clear_but.grid(row=15, column=0, sticky="we", pady=(5, 5))

    treeview = ttk.Treeview(frame2, selectmode="browse", yscrollcommand=scrollbar.set, columns=(1, 2), height=10)
    treeview.pack(expand=True, fill="both")
    scrollbar.config(command=treeview.yview)

    treeview.heading("#0", text="First Name", anchor="center")
    treeview.heading(1, text="Last Name", anchor="center")
    treeview.heading(2, text="Class", anchor="center")

    treeview.column("#0", anchor="w", width=100)
    treeview.column(1, anchor="w", width=100)
    treeview.column(2, anchor="w", width=80)

    treeview.bind("<<TreeviewSelect>>", on_treeview_select)

    treeview_note = ttk.Treeview(frame3, selectmode="browse", yscrollcommand=scrollbar.set, columns=(1, 2), height=10)
    treeview_note.pack(expand=True, fill="both")
    treeview_note.column("#0", anchor="w", width=80)
    treeview_note.column(1, anchor="w", width=50)

    treeview_note.heading("#0", text="Courses", anchor="center")
    treeview_note.heading(1, text="Notes", anchor="center")

    root.update()
    root.minsize(root.winfo_width(), root.winfo_height())
    x_cordinate = int((root.winfo_screenwidth() / 2) - (root.winfo_width() / 2))
    y_cordinate = int((root.winfo_screenheight() / 2) - (root.winfo_height() / 2))
    root.geometry("+{}+{}".format(x_cordinate, y_cordinate - 20))

    fetch_students(treeview)

    root.mainloop()

if __name__ == "__main__":
    create_main_window2()
