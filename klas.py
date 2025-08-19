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

def create_main_window1():
    root = tk.Tk()
    root.geometry("900x450")
    root.tk.call("source", "azure.tcl")
    root.tk.call('set_theme', 'light')
    root.title("Class")
    root.resizable(False, False)

    global connection
    connection = connect_db()

    # Responsive layout
    root.columnconfigure(0, weight=1, uniform="equal")
    root.columnconfigure(1, weight=1, uniform="equal")
    root.rowconfigure(0, weight=1)
    root.rowconfigure(1, weight=1)

    # Frame Information
    frame_Add = ttk.LabelFrame(root, text="Information", padding=(10, 10))
    frame_Add.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    frame_Add.columnconfigure(0, weight=1)
    frame_Add.rowconfigure(5, weight=1)  # Espace vide entre les entrées et les boutons

    # Frame List
    frame_description = ttk.LabelFrame(root, text="Lists", padding=(10, 10))
    frame_description.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
    frame_description.columnconfigure(0, weight=1)
    frame_description.rowconfigure(0, weight=1)

    # Widgets in frame_Add
    label_name = ttk.Label(frame_Add, text="Class Name")
    label_name.grid(row=0, column=0, sticky="w")

    label_entry = ttk.Entry(frame_Add)
    label_entry.grid(row=1, column=0, sticky="nsew", pady=(5, 10))

    label_description = ttk.Label(frame_Add, text="School Year")
    label_description.grid(row=2, column=0, sticky="w")

    label_entry_year = ttk.Entry(frame_Add)
    label_entry_year.grid(row=3, column=0, sticky="we")

    # Variables for checkboxes
    global selected_class
    selected_class = tk.StringVar(value="")

    def select_class(class_name):
        selected_class.set(class_name)
        # Mettre à jour l'état des cases à cocher
        level1.state(['!selected'])
        level2.state(['!selected'])
        level3.state(['!selected'])

        if class_name == "Elementary":
            level1.state(['selected'])
        elif class_name == "Midle":
            level2.state(['selected'])
        elif class_name == "High":
            level3.state(['selected'])

    # Checkbuttons for class levels
    level1 = ttk.Checkbutton(frame_Add, text="Elementary school", command=lambda: select_class("Elementary"))
    level1.grid(row=4, column=0, sticky="w", pady=(5, 5))

    level2 = ttk.Checkbutton(frame_Add, text="Middle school", command=lambda: select_class("Midle"))
    level2.grid(row=5, column=0, sticky="w", pady=(5, 5))

    level3 = ttk.Checkbutton(frame_Add, text="High school", command=lambda: select_class("High"))
    level3.grid(row=6, column=0, sticky="w", pady=(5, 5))

    # Fonction pour ajouter une entrée dans la base de données
    def add_entry():
        class_name = label_entry.get()
        school_year = label_entry_year.get()
        level = selected_class.get()

        if class_name and school_year and level:
            try:
                cursor = connection.cursor()
                cursor.execute(
                    "INSERT INTO class (name_class, school_year, level) VALUES (%s, %s, %s)",
                    (class_name, school_year, level)
                )
                connection.commit()
                cursor.close()

                # Ajoute l'entrée dans le Treeview
                treeview.insert("", "end", text=class_name, values=(school_year, level))
                label_entry.delete(0, tk.END)
                label_entry_year.delete(0, tk.END)
                selected_class.set("")
                select_class("")  # Désélectionner les cases à cocher

                messagebox.showinfo("Success", "Class added successfully")
            except Exception as e:
                connection.rollback()  # Rollback if there was an error
                messagebox.showerror("Error", f"Failed to add entry: {str(e)}")
            finally:
                cursor.close()  # Ensure cursor is closed
        else:
            messagebox.showwarning("Input Error", "Please fill all fields and select a level.")

    # Fonction pour mettre à jour une entrée dans la base de données
    def update_entry():
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a class to update.")
            return

        class_name = label_entry.get()
        school_year = label_entry_year.get()
        level = selected_class.get()

        if class_name and school_year and level:
            try:
                item_id = treeview.item(selected_item, "text")
                cursor = connection.cursor()
                cursor.execute(
                    "UPDATE class SET name_class = %s, school_year = %s, level = %s WHERE name_class = %s",
                    (class_name, school_year, level, item_id)
                )
                connection.commit()
                cursor.close()

                # Mettre à jour l'entrée dans le Treeview
                treeview.item(selected_item, text=class_name, values=(school_year, level))
                # Réinitialiser les champs d'entrée et la sélection
                label_entry.delete(0, tk.END)
                label_entry_year.delete(0, tk.END)
                selected_class.set("")
                select_class("")  # Désélectionner les cases à cocher

                messagebox.showinfo("Success", "Class updated successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update entry: {str(e)}")
        else:
            messagebox.showwarning("Input Error", "Please fill all fields and select a level.")

    # Fonction pour supprimer une entrée de la base de données
    def delete_entry():
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a class to delete.")
            return

        class_name = treeview.item(selected_item, "text")

        try:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM class WHERE name_class = %s", (class_name,))
            connection.commit()
            cursor.close()

            # Supprimer l'entrée du Treeview
            treeview.delete(selected_item)

            messagebox.showinfo("Success", "Class deleted successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete entry: {str(e)}")

    # Fonction pour charger les données depuis la base de données
    def load_data():
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT name_class, school_year, level FROM class")
            rows = cursor.fetchall()

            # Supprimer toutes les entrées actuelles dans le Treeview
            treeview.delete(*treeview.get_children())

            # Insérer chaque ligne dans le Treeview
            for row in rows:
                treeview.insert("", "end", text=row[0], values=(row[1], row[2]))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load data: {str(e)}")
        finally:
            cursor.close()

    # Boutons pour ajouter, mettre à jour et supprimer
    add_button = ttk.Button(frame_Add, text="Add", command=add_entry)
    add_button.grid(row=7, column=0, sticky="w", pady=(5, 5))

    update_button = ttk.Button(frame_Add, text="Update", command=update_entry)
    update_button.grid(row=7, column=0, sticky="e", pady=(5, 5))

    delete_button = ttk.Button(frame_Add, text="Delete", style='Accent.TButton', command=delete_entry)
    delete_button.grid(row=8, column=0, sticky="we", pady=(5, 5))

    def on_klas_selected(event):
        selection_items = treeview.selection()
        if selection_items:
            item = treeview.item(selection_items)

            # Récupérer le nom de la classe
            label_entry.delete(0, tk.END)
            label_entry.insert(tk.END, item['text'])

            # Récupérer l'année scolaire
            label_entry_year.delete(0, tk.END)
            label_entry_year.insert(0, item["values"][0])

            # Récupérer le niveau (level)
            level = item["values"][1]

            # Mettre à jour l'état des cases à cocher en fonction du niveau sélectionné
            selected_class.set(level)
            select_class(level)

    # Treeview in frame_description
    scrollbar = ttk.Scrollbar(frame_description, orient="vertical")
    scrollbar.grid(row=0, column=1, sticky='ns')

    global treeview
    treeview = ttk.Treeview(
        frame_description, 
        selectmode="browse", 
        columns=(1, 2), 
        height=10, 
        yscrollcommand=scrollbar.set
    )
    treeview.grid(row=0, column=0, sticky='nsew')
    scrollbar.config(command=treeview.yview)

    # Treeview headers and columns
    treeview.heading("#0", text="Class Name", anchor="w")
    treeview.heading(1, text="School Year", anchor="w")
    treeview.heading(2, text="Level", anchor="w")

    treeview.column("#0", anchor="w", width=150)
    treeview.column(1, anchor="w", width=150)
    treeview.column(2, anchor="w", width=150)
    treeview.bind("<<TreeviewSelect>>", on_klas_selected)

    # Charger les données au démarrage
    load_data()

    # Center the window on the screen
    root.update()
    root.minsize(root.winfo_width(), root.winfo_height())
    x_cordinate = int((root.winfo_screenwidth() / 2) - (root.winfo_width() / 2))
    y_cordinate = int((root.winfo_screenheight() / 2) - (root.winfo_height() / 2))
    root.geometry(f"+{x_cordinate}+{y_cordinate}")

    root.mainloop()

if __name__ == "__main__":
    create_main_window1()
