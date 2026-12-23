
import tkinter as tk
from tkinter import messagebox
import Form2
import DB_connection


def add_placeholder(entry, placeholder):
    entry.insert(0, placeholder)
    entry.config(fg="grey")

    def on_focus_in(event):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg="black")

    def on_focus_out(event):
        if entry.get() == "":
            entry.insert(0, placeholder)
            entry.config(fg="grey")

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)


def submit():
    name = name_entry.get()
    roll = roll_entry.get()
    course = course_entry.get()
    year = yr_entry.get()

    if (name == "" or name == "Enter your name" or
        roll == "" or roll == "Enter your roll number" or
        course == "" or course == "Enter your course" or
        year == "" or year == "Enter year pursuing in"):

        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    try:
        conn = DB_connection.create_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO Student_Records
        (name, roll_num, course, current_year)
        VALUES (%s, %s, %s, %s)
        """

        values = (name, roll, course, year)

        cursor.execute(query, values)
        conn.commit()

        print("Student Name:", name)
        print("Roll Number:", roll)
        print("Course:", course)
        print("Current Year:", year)

        messagebox.showinfo(
            "Success",
            "Student registered successfully!"
        )

        Form2.open_form2()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))

    finally:
        if 'cursor' in locals():
            cursor.close()

        if 'conn' in locals() and conn.is_connected():
            conn.close()


root = tk.Tk()

root.title("Student Registration")
root.geometry("500x400")

form_frame = tk.Frame(
    root,
    bd=2,
    relief="solid",
    padx=20,
    pady=20
)
form_frame.pack(padx=30, pady=30)

heading = tk.Label(form_frame, text="Student Registration")
heading.pack(pady=15)

name_label = tk.Label(form_frame, text="Student Name: ")
name_label.pack()
name_entry = tk.Entry(form_frame)
name_entry.pack()

add_placeholder(name_entry, "Enter your name")

roll_label = tk.Label(form_frame, text="Roll Number: ")
roll_label.pack()
roll_entry = tk.Entry(form_frame)
roll_entry.pack()

add_placeholder(roll_entry, "Enter your roll number")

course_label = tk.Label(form_frame, text="Course: ")
course_label.pack()
course_entry = tk.Entry(form_frame)
course_entry.pack()

add_placeholder(course_entry, "Enter your course")

yr_label = tk.Label(form_frame, text="Current Year: ")
yr_label.pack()
yr_entry = tk.Entry(form_frame)
yr_entry.pack()

add_placeholder(yr_entry, "Enter year pursuing in")

submit_btn = tk.Button(
    form_frame,
    text="Submit",
    command=submit
)
submit_btn.pack(pady=15)

root.mainloop()
