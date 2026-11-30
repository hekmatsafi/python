import tkinter as tk


class KeyTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Keyboard Event Tracker")
        self.root.geometry("500x350")

        self.key_label = tk.Label(root, text="Press any key...", font=("Arial", 14, "bold"), fg="blue")
        self.key_label.pack(pady=10)

        self.status_label = tk.Label(root, text="Status: Ready", font=("Arial", 11), fg="green")
        self.status_label.pack(pady=5)

        instructions = (
            "• Press keys to see keysym & char\n"
            "• Press 'Escape' to clear the display\n"
            "• Press 'Ctrl + S' to show Saved status"
        )
        tk.Label(root, text=instructions, font=("Arial", 10), justify=tk.LEFT, fg="gray").pack(pady=10)

        tk.Label(root, text="Type inside this Entry box to compare focus behavior:", font=("Arial", 10)).pack()
        self.entry_box = tk.Entry(root, font=("Arial", 12), width=30)
        self.entry_box.pack(pady=5)

        self.root.bind("<KeyPress>", self.log_key_press)
        self.root.bind("<Escape>", self.clear_display)
        self.root.bind("<Control-s>", self.show_saved_status)  # Windows/Linux/Mac global Ctrl+S binding
        self.root.bind("<Control-S>", self.show_saved_status)  # Handles CapsLock variation

    def log_key_press(self, event):
        focused_widget = self.root.focus_get()
        focus_status = "Inside Entry Box" if focused_widget == self.entry_box else "Main Window (Root)"

        char_val = repr(event.char) if event.char else "None"

        self.key_label.config(
            text=f"Last Key -> keysym: '{event.keysym}' | char: {char_val}"
        )
        self.status_label.config(
            text=f"Focus: {focus_status} | Event source: {event.widget}"
        )

    def clear_display(self, event):
        self.key_label.config(text="Display Cleared")
        self.status_label.config(text="Status: Reset via Escape")
        return "break"

    def show_saved_status(self, event):
        self.status_label.config(text="Status: File 'Saved' successfully!")
        return "break"


if __name__ == "__main__":
    root = tk.Tk()
    app = KeyTrackerApp(root)
    root.mainloop()
