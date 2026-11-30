import tkinter as tk


class MouseTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mouse Event Tracker")
        self.root.geometry("500x1000")

        self.double_click_count = 0

        self.frame = tk.Frame(root, bg="black", highlightbackground="darkgray", highlightthickness=2)
        self.frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(20, 10))

        self.status_label = tk.Label(root, text="Move your mouse into the frame to start", font=("Arial", 12), bd=1,
                                     relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(fill=tk.X, side=tk.BOTTOM, ipady=5)

        self.frame.bind("<Motion>", self.show_coordinates)
        self.frame.bind("<Button-1>", self.show_left_click)
        self.frame.bind("<Double-Button-1>", self.count_double_clicks)
        self.frame.bind("<Enter>", self.on_enter)
        self.frame.bind("<Leave>", self.on_leave)

    def show_coordinates(self, event):
        # Displays current x and y coordinates relative to the frame
        self.status_label.config(text=f"Mouse Position: X={event.x}, Y={event.y}")

    def show_left_click(self, event):

        self.status_label.config(text=f"Left Click detected at X={event.x}, Y={event.y}")

    def count_double_clicks(self, event):

        self.double_click_count += 1
        self.status_label.config(text=f"Double Clicked! Total count: {self.double_click_count}")

    def on_enter(self, event):

        self.frame.config(bg="aliceblue")  # Subtle color change for visual feedback
        self.status_label.config(text="Mouse entered the interactive area.")

    def on_leave(self, event):
        # Updates status when mouse leaves the frame
        self.frame.config(bg="lightgray")
        self.status_label.config(text="Mouse left the interactive area.")


if __name__ == "__main__":
    root = tk.Tk()
    app = MouseTrackerApp(root)
    root.mainloop()
