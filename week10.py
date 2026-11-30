import tkinter as tk
from tkinter import ttk


class SettingsApp:

    def __init__(self, root):
        self.root = root
        self.root.title("App Settings")
        self.root.geometry("450x600")

        self.email_var = tk.BooleanVar(value=True)
        self.sms_var = tk.BooleanVar(value=False)
        self.desktop_var = tk.BooleanVar(value=True)

        self.theme_var = tk.StringVar(value="System")

        self.volume_var = tk.IntVar(value=50)

        self.lang_var = tk.StringVar(value="English")

        notif_frame = ttk.LabelFrame(root, text="Notifications", padding=10)
        notif_frame.pack(fill="x", padx=15, pady=10)

        ttk.Checkbutton(
            notif_frame, text="Email Alerts", variable=self.email_var
        ).pack(anchor="w", pady=2)
        ttk.Checkbutton(
            notif_frame, text="SMS Alerts", variable=self.sms_var
        ).pack(anchor="w", pady=2)
        ttk.Checkbutton(
            notif_frame, text="Desktop Notifications", variable=self.desktop_var
        ).pack(anchor="w", pady=2)

        theme_frame = ttk.LabelFrame(root, text="Appearance Theme", padding=10)
        theme_frame.pack(fill="x", padx=15, pady=10)

        ttk.Radiobutton(
            theme_frame, text="Light", variable=self.theme_var, value="Light"
        ).pack(anchor="w", pady=2)
        ttk.Radiobutton(
            theme_frame, text="Dark", variable=self.theme_var, value="Dark"
        ).pack(anchor="w", pady=2)
        ttk.Radiobutton(
            theme_frame, text="System", variable=self.theme_var, value="System"
        ).pack(anchor="w", pady=2)

        sound_frame = ttk.LabelFrame(root, text="Sound Settings", padding=10)
        sound_frame.pack(fill="x", padx=15, pady=10)

        ttk.Label(sound_frame, text="Notification Volume:").pack(
            anchor="w", pady=2
        )
        volume_scale = ttk.Scale(
            sound_frame,
            from_=0,
            to=100,
            orient="horizontal",
            variable=self.volume_var,
        )
        volume_scale.pack(fill="x", pady=5)

        lang_frame = ttk.LabelFrame(root, text="Localization", padding=10)
        lang_frame.pack(fill="x", padx=15, pady=10)

        ttk.Label(lang_frame, text="Language:").pack(
            side="left", padx=(0, 10)
        )
        languages = ["English", "Spanish", "French", "German", "Mandarin"]
        self.lang_combobox = ttk.Combobox(
            lang_frame,
            textvariable=self.lang_var,
            values=languages,
            state="readonly",
        )
        self.lang_combobox.pack(side="left", fill="x", expand=True)

        btn_frame = ttk.Frame(root, padding=10)
        btn_frame.pack(fill="x", padx=15, pady=5)

        save_btn = ttk.Button(btn_frame, text="Save Settings", command=self.save_settings)
        save_btn.pack(side="right", padx=5)

        reset_btn = ttk.Button(btn_frame, text="Reset", command=self.reset_settings)
        reset_btn.pack(side="right", padx=5)

        summary_frame = ttk.LabelFrame(root, text="Current Summary", padding=10)
        summary_frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.summary_label = ttk.Label(
            summary_frame, text="", justify="left", font=("TkDefaultFont", 10)
        )
        self.summary_label.pack(anchor="nw", fill="both", expand=True)

        self.update_summary_display("Settings loaded.")

    def update_summary_display(self, status_msg):
        email_status = "Enabled" if self.email_var.get() else "Disabled"
        sms_status = "Enabled" if self.sms_var.get() else "Disabled"
        desktop_status = "Enabled" if self.desktop_var.get() else "Disabled"

        summary_text = (
            f"Status: {status_msg}\n"
            f"----------------------------------------\n"
            f"• Email Alerts: {email_status}\n"
            f"• SMS Alerts: {sms_status}\n"
            f"• Desktop Notifications: {desktop_status}\n"
            f"• Theme: {self.theme_var.get()}\n"
            f"• Notification Volume: {self.volume_var.get()}%\n"
            f"• Language: {self.lang_var.get()}"
        )
        self.summary_label.config(text=summary_text)

    def save_settings(self):
        self.update_summary_display("Settings saved successfully!")

    def reset_settings(self):
        self.email_var.set(True)
        self.sms_var.set(False)
        self.desktop_var.set(True)
        self.theme_var.set("System")
        self.volume_var.set(50)
        self.lang_var.set("English")

        self.update_summary_display("Settings reset to defaults.")


if __name__ == "__main__":
    main_window = tk.Tk()
    app = SettingsApp(main_window)
    main_window.mainloop()
