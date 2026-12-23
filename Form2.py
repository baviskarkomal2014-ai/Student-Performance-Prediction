
import tkinter as tk
from tkinter import messagebox, ttk
import DB_connection

def open_form2():

    root = tk.Tk()

    root.title("Student Performance Data")
    root.geometry("650x700")

    form_frame = tk.Frame(
        root, 
        bd = 2, 
        relief = "solid",
        padx=20,
        pady=20
    )
    form_frame.pack(padx=30, pady=30)

    heading = tk.Label(form_frame, text="Student Performance Data")
    heading.pack(pady=15)

    # Student Selection
    student_label = tk.Label(form_frame, text="Select Student:")
    student_label.pack()

    student_var = tk.StringVar()
    student_combo = ttk.Combobox(
        form_frame,
        textvariable=student_var,
        state="readonly",
        width=30
    )
    student_combo.pack()

    student_info = tk.Label(form_frame, text="Select a student")
    student_info.pack(pady=5)

    student_options = {}

    try:
        conn = DB_connection.create_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT student_id, name, roll_num, course, current_year FROM Student_Records")
        students = cursor.fetchall()

        for student in students:
            student_name = student[1] + " - " + student[2]
            student_options[student_name] = student

        student_combo["values"] = list(student_options.keys())

        cursor.close()
        conn.close()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        root.destroy()
        return

    if len(students) == 0:
        messagebox.showwarning("Warning", "No registered students found!")

    def show_student_info(event):
        selected_student = student_combo.get()

        if selected_student in student_options:
            student = student_options[selected_student]

            student_info.config(
                text=f"Name: {student[1]} | Roll No: {student[2]}"
            )

    student_combo.bind("<<ComboboxSelected>>", show_student_info)

    heading = tk.Label(form_frame, text="Study Hours and Marks")
    heading.pack(pady=20)

    # Study Hours
    study_label = tk.Label(form_frame, text="Study Hours:")
    study_label.pack()
    study_entry = tk.Entry(form_frame)
    study_entry.pack()

    marks1_label = tk.Label(form_frame, text="1st Attempt Marks:")
    marks1_label.pack()
    marks1_entry = tk.Entry(form_frame)
    marks1_entry.pack()

    marks4_label = tk.Label(form_frame, text="4th Attempt Marks:")
    marks4_label.pack()
    marks4_entry = tk.Entry(form_frame)
    marks4_entry.pack()

    marks8_label = tk.Label(form_frame, text="8th Attempt Marks:")
    marks8_label.pack()
    marks8_entry = tk.Entry(form_frame)
    marks8_entry.pack()

    marks12_label = tk.Label(form_frame, text="12th Attempt Marks:")
    marks12_label.pack()
    marks12_entry = tk.Entry(form_frame)
    marks12_entry.pack()

    marks16_label = tk.Label(form_frame, text="16th Attempt Marks:")
    marks16_label.pack()
    marks16_entry = tk.Entry(form_frame)
    marks16_entry.pack()

    marks20_label = tk.Label(form_frame, text="20th Attempt Marks:")
    marks20_label.pack()
    marks20_entry = tk.Entry(form_frame)
    marks20_entry.pack()

    def submit():

        selected_student = student_combo.get()

        if selected_student == "":
            messagebox.showwarning("Warning", "Please select a student!")
            return

        student = student_options[selected_student]

        study_hours = study_entry.get()
        marks1 = marks1_entry.get()
        marks4 = marks4_entry.get()
        marks8 = marks8_entry.get()
        marks12 = marks12_entry.get()
        marks16 = marks16_entry.get()
        marks20 = marks20_entry.get()

        print("Student Name:", student[1])
        print("Roll Number:", student[2])
        print("Course:", student[3])
        print("Current Year:", student[4])

        print("Study Hours:", study_hours)
        print("1st Attempt:", marks1)
        print("4th Attempt:", marks4)
        print("8th Attempt:", marks8)
        print("12th Attempt:", marks12)
        print("16th Attempt:", marks16)
        print("20th Attempt:", marks20)

        if study_hours == "" or marks1 == "" or marks4 == "" or marks8 == "" or marks12 == "" or marks16 == "" or marks20 == "":
            messagebox.showwarning("Warning", "Please fill all the fields!")
            return

        try:
            marks1 = float(marks1)
            marks4 = float(marks4)
            marks8 = float(marks8)
            marks12 = float(marks12)
            marks16 = float(marks16)
            marks20 = float(marks20)
            study_hours = float(study_hours)

        except ValueError:
            messagebox.showerror("Error", "Please enter numeric values only!")
            return

        if study_hours < 0:
            messagebox.showerror("Invalid Study Hours", "Study hours cannot be negative!")
            return

        if not (0 <= marks1 <= 50 and
            0 <= marks4 <= 50 and
            0 <= marks8 <= 50 and
            0 <= marks12 <= 50 and
            0 <= marks16 <= 50 and
            0 <= marks20 <= 50):

            messagebox.showerror("Invalid Marks", "Marks must be between 0 and 50!")
            return

        try:
            conn = DB_connection.create_connection()
            cursor = conn.cursor()

            query = """
            UPDATE Student_Records
            SET study_hours = %s,
                attempt1_marks = %s,
                attempt4_marks = %s,
                attempt8_marks = %s,
                attempt12_marks = %s,
                attempt16_marks = %s,
                attempt20_marks = %s
            WHERE student_id = %s
            """

            values = (
                study_hours, marks1, marks4, marks8,
                marks12, marks16, marks20, student[0]
            )

            cursor.execute(query, values)
            conn.commit()

            messagebox.showinfo("Success", "Student performance data saved successfully!")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        finally:
            if 'cursor' in locals():
                cursor.close()
            if 'conn' in locals() and conn.is_connected():
                conn.close()

    submit_btn = tk.Button(form_frame, text = "Submit", command=submit)
    submit_btn.pack(pady=15)

    root.mainloop()

if __name__ == "__main__":
    open_form2()