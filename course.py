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

def load_courses():
    for row in treeview.get_children():
        treeview.delete(row)

    if connection is not None:
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT id_course, name_course, description_course FROM course")
            courses = cursor.fetchall()
            for course in courses:
                treeview.insert("", "end", iid=course[0], text=course[1], values=(course[2],))
            cursor.close()
        except Exception as e:
            messagebox.showerror("Database Query Error", str(e))

def load_teachers():
    if connection is not None:
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT id_teacher, last_name, first_name FROM teacher")
            teachers = cursor.fetchall()
            cursor.close()
            return teachers
        except Exception as e:
            messagebox.showerror("Database Query Error", str(e))
            return []

def load_classes():
    if connection is not None:
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT id_class, name_class FROM class")
            classes = cursor.fetchall()
            cursor.close()
            return classes
        except Exception as e:
            messagebox.showerror("Database Query Error", str(e))
            return []

def add_course():
    name = label_entry.get()
    description = description_text.get("1.0", "end-1c")
    teacher_id = teacher_combobox.get().split(" - ")[0]
    class_id = class_combobox.get().split(" - ")[0]

    if not name or not description or not teacher_id or not class_id:
        messagebox.showwarning("Input Error", "Please enter all fields: name, description, teacher ID, and class ID.")
        return

    if connection is not None:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO course (name_course, description_course, teacher_id_teacher, class_id_class) VALUES (%s, %s, %s, %s)", 
                (name, description, teacher_id, class_id)
            )
            connection.commit()
            cursor.close()
            load_courses()
            label_entry.delete(0, 'end')
            description_text.delete("1.0", "end")
            teacher_combobox.set('')
            class_combobox.set('')
            messagebox.showinfo("Success", "Course added successfully.")
        except Exception as e:
            messagebox.showerror("Database Insert Error", str(e))

def update_course():
    selected_item = treeview.selection()
    if not selected_item:
        messagebox.showwarning("Selection Error", "Please select a course to update.")
        return

    name = label_entry.get()
    description = description_text.get("1.0", "end-1c")
    teacher_id = teacher_combobox.get().split(" - ")[0]
    class_id = class_combobox.get().split(" - ")[0]
    current_id = selected_item[0]

    if not name or not description or not teacher_id or not class_id:
        messagebox.showwarning("Input Error", "Please enter all fields: name, description, teacher ID, and class ID.")
        return

    if connection is not None:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "UPDATE course SET name_course = %s, description_course = %s, teacher_id_teacher = %s, class_id_class = %s WHERE id_course = %s", 
                (name, description, teacher_id, class_id, current_id)
            )
            connection.commit()
            cursor.close()
            load_courses()
            label_entry.delete(0, 'end')
            description_text.delete("1.0", "end")
            teacher_combobox.set('')
            class_combobox.set('')
            messagebox.showinfo("Success", "Course updated successfully.")
        except Exception as e:
            messagebox.showerror("Database Update Error", str(e))

def delete_course():
    selected_item = treeview.selection()
    if not selected_item:
        messagebox.showwarning("Selection Error", "Please select a course to delete.")
        return

    current_id = selected_item[0]

    if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete the course with ID '{current_id}'?"):
        if connection is not None:
            try:
                cursor = connection.cursor()
                cursor.execute("DELETE FROM course WHERE id_course = %s", (current_id,))
                connection.commit()
                cursor.close()
                load_courses()
                messagebox.showinfo("Success", "Course deleted successfully.")
            except Exception as e:
                messagebox.showerror("Database Delete Error", str(e))

def on_treeview_select(event):
    selected_item = treeview.selection()
    if selected_item:
        course_id = selected_item[0]
        cursor = connection.cursor()
        cursor.execute("SELECT name_course, description_course, teacher_id_teacher, class_id_class FROM course WHERE id_course = %s", (course_id,))
        course_data = cursor.fetchone()
        cursor.close()

        if course_data:
            label_entry.delete(0, 'end')
            label_entry.insert(0, course_data[0])
            description_text.delete("1.0", "end")
            description_text.insert("1.0", course_data[1])

            teacher_id = course_data[2]
            class_id = course_data[3]

            for teacher in load_teachers():
                if teacher[0] == teacher_id:
                    teacher_combobox.set(f"{teacher[0]} - {teacher[1]}")
                    break

            for class_ in load_classes():
                if class_[0] == class_id:
                    class_combobox.set(f"{class_[0]} - {class_[1]}")
                    break

def createwindows():
    global connection, label_entry, description_text, teacher_combobox, class_combobox, treeview
    connection = connect_db()

    root = tk.Tk()
    root.geometry("800x500")
    root.tk.call("source", "azure.tcl")
    root.tk.call('set_theme', 'light')
    root.title("Course")

    root.columnconfigure(0, weight=1, uniform="equal")
    root.columnconfigure(1, weight=1, uniform="equal")
    root.rowconfigure(0, weight=1)
    root.rowconfigure(1, weight=1)
    root.resizable(False, False)

    # Frame Information
    frame_Add = ttk.LabelFrame(root, text="Information", padding=(10, 10))
    frame_Add.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    frame_Add.columnconfigure(0, weight=1)
    frame_Add.rowconfigure(5, weight=1)

    # Frame List
    frame_description = ttk.LabelFrame(root, text="Lists", padding=(10, 10))
    frame_description.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
    frame_description.columnconfigure(0, weight=1)
    frame_description.rowconfigure(0, weight=1)

    # Widgets in frame_Add
    label_name = ttk.Label(frame_Add, text="Course Name")
    label_name.grid(row=0, column=0, sticky="w")

    label_entry = ttk.Entry(frame_Add)
    label_entry.grid(row=1, column=0, sticky="nsew", pady=(5, 10))

    label_description = ttk.Label(frame_Add, text="Description")
    label_description.grid(row=2, column=0, sticky="w")

    description_text = tk.Text(frame_Add, height=5, width=50)
    description_text.grid(row=3, column=0, sticky="we", pady=(10, 10))

    label_teacher = ttk.Label(frame_Add, text="Select Teacher")
    label_teacher.grid(row=4, column=0, sticky="w")

    teachers = load_teachers()
    teacher_options = [f"{teacher[0]} - {teacher[1]}" for teacher in teachers]
    teacher_combobox = ttk.Combobox(frame_Add, values=teacher_options)
    teacher_combobox.grid(row=5, column=0, sticky="nsew", pady=(5, 10))

    label_class = ttk.Label(frame_Add, text="Select Class")
    label_class.grid(row=6, column=0, sticky="w")

    classes = load_classes()
    class_options = [f"{class_[0]} - {class_[1]}" for class_ in classes]
    class_combobox = ttk.Combobox(frame_Add, values=class_options)
    class_combobox.grid(row=7, column=0, sticky="nsew", pady=(5, 10))

    add_button = ttk.Button(frame_Add, text="Add", command=add_course)
    add_button.grid(row=8, column=0, sticky="w", pady=(5, 5))

    update_button = ttk.Button(frame_Add, text="Update", command=update_course)
    update_button.grid(row=8, column=0, sticky="e", pady=(5, 5))

    delete_button = ttk.Button(frame_Add, text="Delete", style='Accent.TButton', command=delete_course)
    delete_button.grid(row=9, column=0, sticky="we", pady=(5, 5))

    # Treeview in frame_description
    scrollbar = ttk.Scrollbar(frame_description, orient="vertical")
    scrollbar.grid(row=0, column=1, sticky='ns')

    treeview = ttk.Treeview(
        frame_description, 
        selectmode="browse", 
        yscrollcommand=scrollbar.set,
        columns=("Description"), 
        show="headings"
    )

    treeview.heading("#1", text="Description")
    treeview.heading("#0", text="Name")

    treeview.grid(row=0, column=0, sticky="nsew")
    scrollbar.config(command=treeview.yview)

    treeview.bind('<<TreeviewSelect>>', on_treeview_select)

    load_courses()

    root.mainloop()

    # Close the database connection when the application closes
    if connection is not None:
        connection.close()

if __name__ == "__main__":
    createwindows()
