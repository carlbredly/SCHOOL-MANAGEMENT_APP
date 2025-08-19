import tkinter as tk
from tkinter import ttk
import random
import string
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

def add_super_user_db(login, password):
    """Ajouter un super utilisateur à la table admin."""
    connection = connect_db()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO admin (login, password) VALUES (%s, %s)",
                (login, password)
            )
            connection.commit()
            messagebox.showinfo("Success", "Super user added successfully")
        except Exception as e:
            connection.rollback()
            messagebox.showerror("Error", str(e))
        finally:
            cursor.close()
            connection.close()

def update_super_user_db(login, new_password):
    """Mettre à jour le mot de passe d'un super utilisateur dans la table admin."""
    connection = connect_db()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE admin SET password = %s WHERE login = %s",
                (new_password, login)
            )
            connection.commit()
            messagebox.showinfo("Success", "Super user updated successfully")
        except Exception as e:
            connection.rollback()
            messagebox.showerror("Error", str(e))
        finally:
            cursor.close()
            connection.close()

def delete_super_user_db(login):
    """Supprimer un super utilisateur de la table admin."""
    connection = connect_db()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute(
                "DELETE FROM admin WHERE login = %s",
                (login,)
            )
            connection.commit()
            messagebox.showinfo("Success", "Super user deleted successfully")
        except Exception as e:
            connection.rollback()
            messagebox.showerror("Error", str(e))
        finally:
            cursor.close()
            connection.close()

def load_data(treeview):
    """Charger les données de la table admin dans le Treeview."""
    connection = connect_db()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT login, password FROM admin")
            rows = cursor.fetchall()
            for row in rows:
                treeview.insert('', 'end', text=row[0], values=(row[1],))
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            cursor.close()
            connection.close()

def create_main_window():
    root = tk.Tk()
    root.geometry("800x450")
    root.tk.call("source", "azure.tcl")
    root.tk.call('set_theme', 'light')
    root.title("Super User Management")
    root.resizable(False, False)

    # Responsive layout
    root.columnconfigure(0, weight=1, uniform="equal")
    root.columnconfigure(1, weight=1, uniform="equal")
    root.rowconfigure(0, weight=1)

    # Frame Add
    frame_Add = ttk.LabelFrame(root, text="Add Super User", padding=(10, 10))
    frame_Add.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    frame_Add.columnconfigure(0, weight=1)

    # Frame List
    frame_description = ttk.LabelFrame(root, text="Lists", padding=(10, 10))
    frame_description.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
    frame_description.columnconfigure(0, weight=1)

    # Widgets in frame_Add
    label_name = ttk.Label(frame_Add, text="Login")
    label_name.grid(row=0, column=0, sticky="w")

    label_entry = ttk.Entry(frame_Add)
    label_entry.grid(row=1, column=0, sticky="nsew", pady=(5, 10))

    label_password = ttk.Label(frame_Add, text="Password")
    label_password.grid(row=2, column=0, sticky="w")

    entry_password = ttk.Entry(frame_Add, show="*")
    entry_password.grid(row=3, column=0, sticky="we", pady=(10, 10))

    # Labels dynamiques pour afficher login et password générés
    label_generated_login = ttk.Label(frame_description, text="")
    label_generated_login.grid(row=2, column=0, sticky="e")
    label_generated_pass = ttk.Label(frame_description, text="")
    label_generated_pass.grid(row=3, column=0, sticky="e")

    def generate_credentials():
        """Générer un login et mot de passe aléatoires."""
        generated_login = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
        generated_password = ''.join(random.choices(string.ascii_letters + string.digits, k=12))
        
        # Mise à jour des champs d'entrée
        label_entry.delete(0, tk.END)
        label_entry.insert(0, generated_login)
        entry_password.delete(0, tk.END)
        entry_password.insert(0, generated_password)
        
        # Mise à jour des labels dynamiques
        label_generated_login.config(text=generated_login)
        label_generated_pass.config(text=generated_password)

    def add_user():
        """Ajouter un utilisateur dans la base de données et le Treeview."""
        login = label_entry.get()
        password = entry_password.get()
        if login and password:
            add_super_user_db(login, password)
            treeview.insert('', 'end', text=login, values=(password,))
            clear_entries()

    def clear_entries():
        """Effacer les champs de saisie."""
        label_entry.delete(0, tk.END)
        entry_password.delete(0, tk.END)
        label_generated_login.config(text="")
        label_generated_pass.config(text="")

    def on_treeview_select(event):
        """Remplir les champs d'entrée avec les informations de l'élément sélectionné dans le Treeview."""
        selected_item = treeview.selection()
        if selected_item:
            login = treeview.item(selected_item, "text")
            password = treeview.item(selected_item, "values")[0]
            label_entry.delete(0, tk.END)
            label_entry.insert(0, login)
            entry_password.delete(0, tk.END)
            entry_password.insert(0, password)
            label_login_info.config(text=login)
            label_pass_info.config(text=password)

    def delete_user():
        """Supprimer l'utilisateur sélectionné dans la base de données et le Treeview."""
        selected_item = treeview.selection()
        if selected_item:
            login = treeview.item(selected_item, "text")
            delete_super_user_db(login)
            treeview.delete(selected_item)
            clear_entries()

    def update_user():
        """Mettre à jour les informations de l'utilisateur sélectionné dans la base de données et le Treeview."""
        selected_item = treeview.selection()
        if selected_item:
            login = label_entry.get()
            password = entry_password.get()
            if login and password:
                update_super_user_db(login, password)
                treeview.item(selected_item, text=login, values=(password,))
                clear_entries()

    # Boutons
    add_button = ttk.Button(frame_Add, text="Add", command=add_user)
    add_button.grid(row=6, column=0, sticky="w", pady=(5, 5))

    update_button = ttk.Button(frame_Add, text="Update", command=update_user)
    update_button.grid(row=6, column=0, sticky="e", pady=(5, 5))

    generate_button = ttk.Button(frame_Add, text="Generate", command=generate_credentials)
    generate_button.grid(row=8, column=0, sticky="we", pady=(5, 5))

    clear_button = ttk.Button(frame_Add, text="Clear", command=clear_entries)
    clear_button.grid(row=9, column=0, sticky="we", pady=(5, 5))

    delete_button = ttk.Button(frame_Add, text="Delete", style='Accent.TButton', command=delete_user)
    delete_button.grid(row=10, column=0, sticky="we", pady=(5, 5))

    frame_Add.rowconfigure(5, weight=1)
    frame_description.rowconfigure(1, weight=1)

    # Treeview in frame_description
    scrollbar = ttk.Scrollbar(frame_description, orient="vertical")
    scrollbar.grid(row=0, column=1, sticky='ns')

    treeview = ttk.Treeview(
        frame_description, 
        selectmode="browse", 
        columns=(1,), 
        height=10, 
        yscrollcommand=scrollbar.set
    )
    treeview.grid(row=0, column=0, sticky='nsew')
    scrollbar.config(command=treeview.yview)

    # Treeview headers and columns
    treeview.heading("#0", text="Login", anchor="center")
    treeview.heading(1, text="Password", anchor="center")

    treeview.column("#0", anchor="w", width=150)
    treeview.column(1, anchor="w", width=250)

    # Lier l'événement de sélection d'élément dans le Treeview
    treeview.bind("<<TreeviewSelect>>", on_treeview_select)

    # Charger les données depuis la table admin au démarrage
    load_data(treeview)
    # Labels fixes
    label_login = ttk.Label(frame_description, text="Login")
    label_login.grid(row=2, column=0, sticky="w")
    label_pass = ttk.Label(frame_description, text="Password")
    label_pass.grid(row=3, column=0, sticky="w")

    label_login_info = ttk.Label(frame_description, text="")
    label_login_info.grid(row=2, column=0, sticky="e")
    label_pass_info = ttk.Label(frame_description, text="")
    label_pass_info.grid(row=3, column=0, sticky="e")

    # Center the window on the screen
    root.update()
    root.minsize(root.winfo_width(), root.winfo_height())
    x_coordinate = int((root.winfo_screenwidth() / 2) - (root.winfo_width() / 2))
    y_coordinate = int((root.winfo_screenheight() / 2) - (root.winfo_height() / 2))
    root.geometry("+{}+{}".format(x_coordinate, y_coordinate - 20))

    root.mainloop()

if __name__ == "__main__":
    create_main_window()
