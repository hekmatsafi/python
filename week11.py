import tkinter as tk
from tkinter import messagebox, ttk


class StudentFormApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Information System")
        self.root.geometry("500x700")

        # Main container padding
        main_frame = ttk.Frame(root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # ---------------------------------------------------------------------
        # 1. Personal & Academic Info (Entry, Combobox, Radiobuttons)
        # ---------------------------------------------------------------------
        personal_frame = ttk.LabelFrame(
            main_frame, text=" Personal & Academic Info ", padding="10"
        )
        personal_frame.pack(fill=tk.X, pady=5)

        # Student Name (Entry)
        ttk.Label(personal_frame, text="Student Name:").grid(
            row=0, column=0, sticky=tk.W, pady=5
        )
        self.name_entry = ttk.Entry(personal_frame, width=30)
        self.name_entry.grid(row=0, column=1, sticky=tk.W, pady=5, padx=5)

        # Department (Combobox)
        ttk.Label(personal_frame, text="Department:").grid(
            row=1, column=0, sticky=tk.W, pady=5
        )
        self.dept_combobox = ttk.Combobox(
            personal_frame,
            values=["Computer Science", "Data Science", "Cybersecurity", "IT"],
            state="readonly",
            width=28,
        )
        self.dept_combobox.grid(row=1, column=1, sticky=tk.W, pady=5, padx=5)

        # Study Mode (Radiobuttons)
        ttk.Label(personal_frame, text="Study Mode:").grid(
            row=2, column=0, sticky=tk.NW, pady=5
        )
        self.mode_var = tk.StringVar(value="")  # No default selection initially

        radio_frame = ttk.Frame(personal_frame)
        radio_frame.grid(row=2, column=1, sticky=tk.W, pady=5, padx=5)
        ttk.Radiobutton(
            radio_frame, text="Full-Time", variable=self.mode_var, value="Full-Time"
        ).pack(anchor=tk.W)
        ttk.Radiobutton(
            radio_frame, text="Part-Time", variable=self.mode_var, value="Part-Time"
        ).pack(anchor=tk.W)

        # ---------------------------------------------------------------------
        # 2. Preferences & Experience (Checkbuttons, Scale)
        # ---------------------------------------------------------------------
        pref_frame = ttk.LabelFrame(
            main_frame, text=" Preferences & Experience ", padding="10"
        )
        pref_frame.pack(fill=tk.X, pady=5)

        # Communication Preferences (Checkbuttons)
        ttk.Label(pref_frame, text="Contact Preference:").grid(
            row=0, column=0, sticky=tk.NW, pady=5
        )
        self.email_var = tk.BooleanVar()
        self.sms_var = tk.BooleanVar()

        check_frame = ttk.Frame(pref_frame)
        check_frame.grid(row=0, column=1, sticky=tk.W, pady=5, padx=5)
        ttk.Checkbutton(
            check_frame, text="Email", variable=self.email_var
        ).pack(anchor=tk.W)
        ttk.Checkbutton(check_frame, text="SMS", variable=self.sms_var).pack(
            anchor=tk.W
        )

        # Programming Experience Level (Scale)
        ttk.Label(pref_frame, text="Coding Experience:").grid(
            row=1, column=0, sticky=tk.W, pady=10
        )
        # Standard Tkinter Scale allows a clearer custom label structure
        self.exp_scale = tk.Scale(
            pref_frame,
            from_=1,
            to=10,
            orient=tk.HORIZONTAL,
            length=200,
            tickinterval=2,
        )
        self.exp_scale.set(1)  # Default value
        self.exp_scale.grid(row=1, column=1, sticky=tk.W, pady=5, padx=5)

        # ---------------------------------------------------------------------
        # 3. Technical Skills (Listbox with Multiple Selection)
        # ---------------------------------------------------------------------
        skills_frame = ttk.LabelFrame(
            main_frame, text=" Technical Skills (Select Multiple) ", padding="10"
        )
        skills_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        # Listbox with MULTIPLE export mode
        self.skills_listbox = tk.Listbox(
            skills_frame, selectmode=tk.MULTIPLE, height=5
        )
        self.skills_listbox.pack(
            side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5)
        )

        # Scrollbar for Listbox
        scrollbar = ttk.Scrollbar(
            skills_frame, orient=tk.VERTICAL, command=self.skills_listbox.yview
        )
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.skills_listbox.config(yscrollcommand=scrollbar.set)

        # Insert Skill Items
        skills = [
            "Python",
            "Java",
            "C++",
            "SQL",
            "HTML/CSS",
            "JavaScript",
            "Git/Version Control",
        ]
        for skill in skills:
            self.skills_listbox.insert(tk.END, skill)

        # ---------------------------------------------------------------------
        # 4. Action Button
        # ---------------------------------------------------------------------
        self.submit_btn = ttk.Button(
            main_frame, text="Submit Registration", command=self.validate_and_submit
        )
        self.submit_btn.pack(pady=15)

    def validate_and_submit(self):
        # 1. Validate Student Name
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Student Name is required.")
            return

        dept = self.dept_combobox.get()
        if not dept:
            messagebox.showerror("Error", "Please select a Department.")
            return

        mode = self.mode_var.get()
        if not mode:
            messagebox.showerror("Error", "Please select a Study Mode.")
            return

        comms = []
        if self.email_var.get():
            comms.append("Email")
        if self.sms_var.get():
            comms.append("SMS")
        comms_str = ", ".join(comms) if comms else "None selected"

        exp_level = self.exp_scale.get()

        selected_indices = self.skills_listbox.curselection()
        selected_skills = [
            self.skills_listbox.get(i) for i in selected_indices
        ]
        skills_str = ", ".join(selected_skills) if selected_skills else "None"

        self.show_summary(name, dept, mode, comms_str, exp_level, skills_str)

    def show_summary(self, name, dept, mode, comms, exp, skills):
        summary_win = tk.Toplevel(self.root)
        summary_win.title("Submission Summary")
        summary_win.geometry("400x350")
        summary_win.grab_set()  # Modal window focus

        frame = ttk.Frame(summary_win, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            frame, text="Registration Successful!", font=("Arial", 14, "bold")
        ).pack(pady=(0, 15))

        details = [
            ("Name:", name),
            ("Department:", dept),
            ("Study Mode:", mode),
            ("Contact By:", comms),
            ("Coding Level:", f"{exp} / 10"),
            ("Skills Chosen:", skills),
        ]

        grid_frame = ttk.Frame(frame)
        grid_frame.pack(fill=tk.X)

        for idx, (label, val) in enumerate(details):
            ttk.Label(grid_frame, text=label, font=("Arial", 10, "bold")).grid(
                row=idx, column=0, sticky=tk.W, pady=4
            )
            ttk.Label(grid_frame, text=val, wraplength=250).grid(
                row=idx, column=1, sticky=tk.W, pady=4, padx=10
            )

        ttk.Button(frame, text="Close", command=summary_win.destroy).pack(
            pady=(20, 0)
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentFormApp(root)
    root.mainloop()
