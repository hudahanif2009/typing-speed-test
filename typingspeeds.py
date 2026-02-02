import tkinter as tk
import random
import time

sentences = [
    "Python is a powerful programming language",
    "Practice makes a person perfect",
    "Typing speed is an important skill",
    "Never stop learning new things",
    "Coding is fun and challenging"
]

BG_COLOR = "#1e1e2e"
TEXT_COLOR = "#f8f8f2"
ACCENT_COLOR = "#6272a4"
BUTTON_COLOR = "#50fa7b"
ERROR_COLOR = "#ff5555"

class TypingTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Tester")
        self.root.geometry("650x420")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)

        self.text = random.choice(sentences)
        self.start_time = None

        # Title
        tk.Label(
            root,
            text="Typing Speed Tester",
            font=("Segoe UI", 20, "bold"),
            fg=BUTTON_COLOR,
            bg=BG_COLOR
        ).pack(pady=15)

        # Sentence display
        self.sentence_label = tk.Label(
            root,
            text=self.text,
            wraplength=600,
            font=("Segoe UI", 14),
            fg=TEXT_COLOR,
            bg=ACCENT_COLOR,
            padx=15,
            pady=10
        )
        self.sentence_label.pack(pady=20)

        # Input box
        self.entry = tk.Entry(
            root,
            font=("Consolas", 14),
            width=50,
            fg=TEXT_COLOR,
            bg="#2b2b3c",
            insertbackground=TEXT_COLOR,
            relief="flat"
        )
        self.entry.pack(pady=10)
        self.entry.config(state="disabled")

        # Start button
        self.start_button = tk.Button(
            root,
            text="Start Test",
            command=self.start_test,
            font=("Segoe UI", 12, "bold"),
            bg=BUTTON_COLOR,
            fg="#000000",
            activebackground="#3be477",
            relief="flat",
            padx=20,
            pady=8
        )
        self.start_button.pack(pady=15)

        # Result label
        self.result_label = tk.Label(
            root,
            text="",
            font=("Segoe UI", 12),
            fg=TEXT_COLOR,
            bg=BG_COLOR
        )
        self.result_label.pack(pady=15)

        # Bind Enter key
        self.root.bind("<Return>", self.end_test)

    def start_test(self):
        self.entry.config(state="normal")
        self.entry.delete(0, tk.END)
        self.entry.focus()
        self.start_time = time.time()
        self.result_label.config(text="")
        self.start_button.config(state="disabled")

    def end_test(self, event):
        if self.start_time is None:
            return

        end_time = time.time()
        typed_text = self.entry.get()
        time_taken = end_time - self.start_time

        words = len(self.text.split())
        wpm = (words / time_taken) * 60

        correct_chars = sum(
            1 for i in range(min(len(self.text), len(typed_text)))
            if self.text[i] == typed_text[i]
        )

        accuracy = (correct_chars / len(self.text)) * 100

        self.result_label.config(
            text=f"⏱ Time: {time_taken:.2f}s   ⌨ Speed: {wpm:.2f} WPM   🎯 Accuracy: {accuracy:.2f}%"
        )

        self.start_time = None
        self.start_button.config(state="normal")
        self.entry.config(state="disabled")


# Run app
root = tk.Tk()
TypingTest(root)
root.mainloop()