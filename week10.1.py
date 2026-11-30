import tkinter as tk
from tkinter import ttk


class CourseSelectionApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Course Selection Dashboard")
        self.root.geometry("450x650")

        self.semester_var = tk.StringVar(value="Fall 2026")

        sem_frame = ttk.LabelFrame(root, text="Select Semester", padding=10)
        sem_frame.pack(fill="x", padx=15, pady=10)

        sem_label = ttk.Label(sem_frame, text="Semester:")
        sem_label.pack(side="left", padx=(0, 10))

        semesters = [
            "Fall 2026",
            "Spring 2027",
            "Summer 2027",
            "Fall 2027",
            "Spring 2028",
        ]
        self.sem_combobox = ttk.Combobox(
            sem_frame,
            textvariable=self.semester_var,
            values=semesters,
            state="readonly",
        )
        self.sem_combobox.pack(side="left", fill="x", expand=True)

        course_frame = ttk.LabelFrame(root, text="Available Courses", padding=10)
        course_frame.pack(fill="both", expand=True, padx=15, pady=5)

        list_container = ttk.Frame(course_frame)
        list_container.pack(fill="both", expand=True)

        self.course_listbox = tk.Listbox(
            list_container,
            selectmode=tk.EXTENDED,
            exportselection=False,
            font=("TkDefaultFont", 10),
        )
        self.course_listbox.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            list_container, orient="vertical", command=self.course_listbox.yview
        )
        scrollbar.pack(side="right", fill="y")
        self.course_listbox.config(yscrollcommand=scrollbar.set)

        courses = [
            "Introduction to Computer Science",
            "Data Structures & Algorithms",
            "Web Development Fundamentals",
            "Database Management Systems",
            "Artificial Intelligence",
            "Software Engineering",
            "Linear Algebra",
            "Discrete Mathematics",
            "Calculus I",
            "Cybersecurity Essentials",
            "Mobile App Development",
            "Cloud Computing Infrastructure",
        ]
        for course in courses:
            self.course_listbox.insert(tk.END, course)

        self.course_listbox.bind("<<ListboxSelect>>", self.on_selection_change)

        self.counter_label = ttk.Label(
            course_frame, text="Selected: 0 courses", font=("TkDefaultFont", 9, "italic")
        )
        self.counter_label.pack(anchor="w", pady=(5, 0))

        btn_frame = ttk.Frame(root, padding=10)
        btn_frame.pack(fill="x", padx=15, pady=5)

        submit_btn = ttk.Button(
            btn_frame, text="Submit Enrollment", command=self.submit_selection
        )
        submit_btn.pack(side="right", padx=5)

        clear_btn = ttk.Button(
            btn_frame, text="Clear Selection", command=self.clear_selection
        )
        clear_btn.pack(side="right", padx=5)

        summary_frame = ttk.LabelFrame(root, text="Enrollment Summary", padding=10)
        summary_frame.pack(fill="x", padx=15, pady=10)

        self.summary_text = tk.Text(
            summary_frame, height=8, wrap="word", state="disabled", bg="#f9f9f9"
        )
        self.summary_text.pack(fill="x", expand=True)

    def on_selection_change(self, event):
        """Triggers every time the user selects or deselects a course."""
        selected_indices = self.course_listbox.curselection()
        count = len(selected_indices)
        self.counter_label.config(text=f"Selected: {count} course{'s' if count != 1 else ''}")

    def clear_selection(self):
        """Clears all choices from the listbox and updates UI labels."""
        self.course_listbox.selection_clear(0, tk.END)
        self.on_selection_change(None)

    def submit_selection(self):
        """Aggregates semester and selected items to display in the text pane."""
        selected_indices = self.course_listbox.curselection()
        selected_courses = [self.course_listbox.get(i) for i in selected_indices]
        chosen_semester = self.semester_var.get()

        self.summary_text.config(state="normal")
        self.summary_text.delete("1.0", tk.END)

        if not selected_courses:
            self.summary_text.insert(
                tk.END, f"Semester: {chosen_semester}\n\n[No courses selected! Please click to select.]"
            )
        else:
            self.summary_text.insert(tk.END, f"Semester Target: {chosen_semester}\n")
            self.summary_text.insert(
                tk.END, f"Enrolled Courses ({len(selected_courses)}):\n"
            )
            for course in selected_courses:
                self.summary_text.insert(tk.END, f" - {course}\n")

        self.summary_text.config(state="disabled")


if __name__ == "__main__":
    main_window = tk.Tk()
    app = CourseSelectionApp(main_window)
    main_window.mainloop()
