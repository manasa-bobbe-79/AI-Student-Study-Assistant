import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import random
from datetime import datetime


# ============================================================
# AI-POWERED STUDENT STUDY ASSISTANT
# ============================================================

class StudyAssistant:

    def __init__(self, root):
        self.root = root
        self.root.title("AI Study Assistant")
        self.root.geometry("1000x650")
        self.root.minsize(900, 600)

        # Colors
        self.primary = "#2563EB"
        self.dark = "#172033"
        self.background = "#F4F7FB"
        self.white = "#FFFFFF"
        self.success = "#16A34A"
        self.danger = "#DC2626"
        self.warning = "#F59E0B"

        self.root.configure(bg=self.background)

        # Database
        self.connection = sqlite3.connect("study_assistant.db")
        self.cursor = self.connection.cursor()

        self.create_database()

        # Timer variables
        self.timer_running = False
        self.timer_seconds = 0

        # Quiz variables
        self.quiz_questions = []
        self.quiz_index = 0
        self.quiz_score = 0

        self.show_welcome()

    # ========================================================
    # DATABASE
    # ========================================================

    def create_database(self):

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS profile (
                id INTEGER PRIMARY KEY,
                name TEXT,
                course TEXT,
                year TEXT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject TEXT,
                title TEXT,
                content TEXT,
                created TEXT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS quiz_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER,
                total INTEGER,
                date TEXT
            )
        """)

        self.connection.commit()

    # ========================================================
    # COMMON UI
    # ========================================================

    def clear_window(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    def create_button(self, parent, text, command,
                      color=None, width=18):

        if color is None:
            color = self.primary

        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            width=width,
            height=2
        )

        return button

    def header(self, title, subtitle=""):

        frame = tk.Frame(
            self.root,
            bg=self.primary,
            height=90
        )

        frame.pack(fill="x")
        frame.pack_propagate(False)

        tk.Label(
            frame,
            text=title,
            bg=self.primary,
            fg="white",
            font=("Arial", 25, "bold")
        ).pack(pady=(15, 0))

        if subtitle:
            tk.Label(
                frame,
                text=subtitle,
                bg=self.primary,
                fg="white",
                font=("Arial", 10)
            ).pack()

    # ========================================================
    # WELCOME SCREEN
    # ========================================================

    def show_welcome(self):

        self.clear_window()

        main = tk.Frame(
            self.root,
            bg=self.background
        )

        main.pack(expand=True, fill="both")

        tk.Label(
            main,
            text="🤖",
            bg=self.background,
            font=("Arial", 60)
        ).pack(pady=(50, 5))

        tk.Label(
            main,
            text="AI STUDY ASSISTANT",
            bg=self.background,
            fg=self.dark,
            font=("Arial", 30, "bold")
        ).pack()

        tk.Label(
            main,
            text="Your smart companion for better learning",
            bg=self.background,
            fg="#64748B",
            font=("Arial", 14)
        ).pack(pady=10)

        card = tk.Frame(
            main,
            bg=self.white,
            padx=40,
            pady=30
        )

        card.pack(pady=25)

        tk.Label(
            card,
            text="Study smarter. Track progress. Achieve more.",
            bg=self.white,
            fg=self.dark,
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        self.create_button(
            card,
            "🚀 GET STARTED",
            self.profile_screen,
            self.primary,
            25
        ).pack(pady=15)

    # ========================================================
    # PROFILE
    # ========================================================

    def profile_screen(self):

        self.clear_window()

        self.header(
            "👤 Student Profile",
            "Set up your learning profile"
        )

        container = tk.Frame(
            self.root,
            bg=self.background
        )

        container.pack(expand=True)

        tk.Label(
            container,
            text="Student Name",
            bg=self.background,
            font=("Arial", 12, "bold")
        ).pack(pady=(30, 5))

        name_entry = tk.Entry(
            container,
            font=("Arial", 13),
            width=35
        )

        name_entry.pack()

        tk.Label(
            container,
            text="Course / Branch",
            bg=self.background,
            font=("Arial", 12, "bold")
        ).pack(pady=(20, 5))

        course_entry = tk.Entry(
            container,
            font=("Arial", 13),
            width=35
        )

        course_entry.pack()

        tk.Label(
            container,
            text="Year",
            bg=self.background,
            font=("Arial", 12, "bold")
        ).pack(pady=(20, 5))

        year_entry = tk.Entry(
            container,
            font=("Arial", 13),
            width=35
        )

        year_entry.pack()

        def save_profile():

            name = name_entry.get().strip()
            course = course_entry.get().strip()
            year = year_entry.get().strip()

            if not name or not course or not year:
                messagebox.showwarning(
                    "Missing Information",
                    "Please fill all fields."
                )
                return

            self.cursor.execute(
                "DELETE FROM profile"
            )

            self.cursor.execute(
                "INSERT INTO profile VALUES (1, ?, ?, ?)",
                (name, course, year)
            )

            self.connection.commit()

            self.dashboard()

        self.create_button(
            container,
            "SAVE & CONTINUE",
            save_profile,
            self.success,
            25
        ).pack(pady=30)

    # ========================================================
    # DASHBOARD
    # ========================================================

    def dashboard(self):

        self.clear_window()

        self.header(
            "🤖 AI Study Assistant",
            "Your personalized learning dashboard"
        )

        profile = self.cursor.execute(
            "SELECT * FROM profile"
        ).fetchone()

        name = profile[1] if profile else "Student"

        tk.Label(
            self.root,
            text=f"Welcome, {name}! 👋",
            bg=self.background,
            fg=self.dark,
            font=("Arial", 22, "bold")
        ).pack(pady=20)

        cards = tk.Frame(
            self.root,
            bg=self.background
        )

        cards.pack()

        options = [
            ("📚", "Subjects", self.subjects_screen),
            ("📝", "Notes", self.notes_screen),
            ("❓", "Quiz", self.quiz_screen),
            ("⏱️", "Study Timer", self.timer_screen),
            ("📊", "Progress", self.progress_screen),
            ("🧠", "AI Recommendations",
             self.recommendation_screen)
        ]

        for index, (icon, text, command) in enumerate(options):

            row = index // 3
            column = index % 3

            card = tk.Frame(
                cards,
                bg=self.white,
                width=240,
                height=130,
                relief="flat"
            )

            card.grid(
                row=row,
                column=column,
                padx=12,
                pady=12
            )

            card.grid_propagate(False)

            tk.Label(
                card,
                text=icon,
                bg=self.white,
                font=("Arial", 30)
            ).pack(pady=(15, 3))

            tk.Button(
                card,
                text=text,
                command=command,
                bg=self.white,
                fg=self.primary,
                font=("Arial", 12, "bold"),
                relief="flat",
                cursor="hand2"
            ).pack()

        self.create_button(
            self.root,
            "🚪 EXIT",
            self.close_application,
            self.danger,
            15
        ).pack(pady=15)

    # ========================================================
    # SUBJECTS
    # ========================================================

    def subjects_screen(self):

        self.clear_window()

        self.header(
            "📚 Subjects",
            "Manage your study subjects"
        )

        frame = tk.Frame(
            self.root,
            bg=self.background
        )

        frame.pack(pady=25)

        entry = tk.Entry(
            frame,
            font=("Arial", 13),
            width=35
        )

        entry.grid(row=0, column=0, padx=10)

        def add_subject():

            name = entry.get().strip()

            if not name:
                return

            try:

                self.cursor.execute(
                    "INSERT INTO subjects(name) VALUES (?)",
                    (name,)
                )

                self.connection.commit()

                entry.delete(0, tk.END)

                load_subjects()

            except sqlite3.IntegrityError:

                messagebox.showwarning(
                    "Subject Exists",
                    "This subject already exists."
                )

        self.create_button(
            frame,
            "ADD SUBJECT",
            add_subject,
            self.success,
            15
        ).grid(row=0, column=1)

        listbox = tk.Listbox(
            self.root,
            width=55,
            height=12,
            font=("Arial", 12)
        )

        listbox.pack(pady=10)

        def load_subjects():

            listbox.delete(0, tk.END)

            rows = self.cursor.execute(
                "SELECT name FROM subjects"
            ).fetchall()

            for row in rows:
                listbox.insert(
                    tk.END,
                    "📘 " + row[0]
                )

        load_subjects()

        self.create_button(
            self.root,
            "← BACK",
            self.dashboard,
            self.dark,
            15
        ).pack(pady=15)

    # ========================================================
    # NOTES
    # ========================================================

    def notes_screen(self):

        self.clear_window()

        self.header(
            "📝 Study Notes",
            "Create and manage your notes"
        )

        container = tk.Frame(
            self.root,
            bg=self.background
        )

        container.pack(pady=20)

        tk.Label(
            container,
            text="Subject:",
            bg=self.background
        ).grid(row=0, column=0, padx=5)

        subject = ttk.Combobox(
            container,
            width=25
        )

        subjects = self.cursor.execute(
            "SELECT name FROM subjects"
        ).fetchall()

        subject["values"] = [x[0] for x in subjects]

        subject.grid(row=0, column=1, padx=5)

        tk.Label(
            container,
            text="Title:",
            bg=self.background
        ).grid(row=1, column=0, pady=10)

        title_entry = tk.Entry(
            container,
            width=30
        )

        title_entry.grid(row=1, column=1)

        text = tk.Text(
            self.root,
            width=80,
            height=12,
            font=("Arial", 11)
        )

        text.pack(pady=10)

        def save_note():

            sub = subject.get()
            title = title_entry.get().strip()
            content = text.get("1.0", tk.END).strip()

            if not sub or not title or not content:

                messagebox.showwarning(
                    "Missing Information",
                    "Fill subject, title and note."
                )

                return

            self.cursor.execute(
                """
                INSERT INTO notes
                (subject, title, content, created)
                VALUES (?, ?, ?, ?)
                """,
                (
                    sub,
                    title,
                    content,
                    datetime.now().strftime(
                        "%Y-%m-%d %H:%M"
                    )
                )
            )

            self.connection.commit()

            messagebox.showinfo(
                "Saved",
                "Note saved successfully!"
            )

            title_entry.delete(0, tk.END)
            text.delete("1.0", tk.END)

        buttons = tk.Frame(
            self.root,
            bg=self.background
        )

        buttons.pack()

        self.create_button(
            buttons,
            "💾 SAVE NOTE",
            save_note,
            self.success,
            18
        ).grid(row=0, column=0, padx=10)

        self.create_button(
            buttons,
            "← BACK",
            self.dashboard,
            self.dark,
            18
        ).grid(row=0, column=1, padx=10)

    # ========================================================
    # QUIZ
    # ========================================================

    def quiz_screen(self):

        self.clear_window()

        self.header(
            "❓ Quick Quiz",
            "Test your knowledge"
        )

        questions = [
            (
                "Which language is commonly used for AI?",
                ["Python", "HTML", "CSS", "SQL"],
                "Python"
            ),
            (
                "What does CPU stand for?",
                [
                    "Central Processing Unit",
                    "Computer Personal Unit",
                    "Central Program Utility",
                    "Control Processing User"
                ],
                "Central Processing Unit"
            ),
            (
                "Which data structure uses key-value pairs?",
                ["List", "Tuple", "Dictionary", "Set"],
                "Dictionary"
            ),
            (
                "Which keyword defines a function in Python?",
                ["function", "define", "def", "fun"],
                "def"
            ),
            (
                "Which library is used for Python GUI?",
                ["Tkinter", "NumPy", "Pandas", "Matplotlib"],
                "Tkinter"
            )
        ]

        random.shuffle(questions)

        self.quiz_questions = questions
        self.quiz_index = 0
        self.quiz_score = 0

        self.show_question()

    def show_question(self):

        self.clear_window()

        self.header(
            "❓ Quiz",
            f"Question {self.quiz_index + 1} "
            f"of {len(self.quiz_questions)}"
        )

        question, options, answer = \
            self.quiz_questions[self.quiz_index]

        tk.Label(
            self.root,
            text=question,
            bg=self.background,
            fg=self.dark,
            font=("Arial", 17, "bold"),
            wraplength=700
        ).pack(pady=40)

        selected = tk.StringVar()

        for option in options:

            tk.Radiobutton(
                self.root,
                text=option,
                variable=selected,
                value=option,
                bg=self.background,
                font=("Arial", 13),
                cursor="hand2"
            ).pack(anchor="center", pady=5)

        def next_question():

            if not selected.get():

                messagebox.showwarning(
                    "Select Answer",
                    "Please select an answer."
                )

                return

            if selected.get() == answer:
                self.quiz_score += 1

            self.quiz_index += 1

            if self.quiz_index < len(self.quiz_questions):
                self.show_question()
            else:
                self.finish_quiz()

        self.create_button(
            self.root,
            "NEXT →",
            next_question,
            self.primary,
            18
        ).pack(pady=30)

    def finish_quiz(self):

        total = len(self.quiz_questions)

        self.cursor.execute(
            """
            INSERT INTO quiz_results
            (score, total, date)
            VALUES (?, ?, ?)
            """,
            (
                self.quiz_score,
                total,
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M"
                )
            )
        )

        self.connection.commit()

        percentage = (
            self.quiz_score / total
        ) * 100

        messagebox.showinfo(
            "Quiz Completed",
            f"Your Score: {self.quiz_score}/{total}\n"
            f"Percentage: {percentage:.1f}%"
        )

        self.dashboard()

    # ========================================================
    # TIMER
    # ========================================================

    def timer_screen(self):

        self.clear_window()

        self.header(
            "⏱️ Study Timer",
            "Focus on your studies"
        )

        timer_label = tk.Label(
            self.root,
            text="25:00",
            bg=self.background,
            fg=self.primary,
            font=("Arial", 60, "bold")
        )

        timer_label.pack(pady=60)

        minutes = tk.IntVar(value=25)

        entry = tk.Entry(
            self.root,
            textvariable=minutes,
            width=10,
            font=("Arial", 14),
            justify="center"
        )

        entry.pack()

        def start_timer():

            try:

                self.timer_seconds = minutes.get() * 60

                self.timer_running = True

                countdown()

            except Exception:

                messagebox.showerror(
                    "Error",
                    "Enter a valid number."
                )

        def countdown():

            if not self.timer_running:
                return

            mins = self.timer_seconds // 60
            secs = self.timer_seconds % 60

            timer_label.config(
                text=f"{mins:02d}:{secs:02d}"
            )

            if self.timer_seconds > 0:

                self.timer_seconds -= 1

                self.root.after(
                    1000,
                    countdown
                )

            else:

                self.timer_running = False

                messagebox.showinfo(
                    "Study Session Complete",
                    "Great job! Take a short break."
                )

        def stop_timer():

            self.timer_running = False

        buttons = tk.Frame(
            self.root,
            bg=self.background
        )

        buttons.pack(pady=25)

        self.create_button(
            buttons,
            "▶ START",
            start_timer,
            self.success,
            15
        ).grid(row=0, column=0, padx=10)

        self.create_button(
            buttons,
            "⏹ STOP",
            stop_timer,
            self.danger,
            15
        ).grid(row=0, column=1, padx=10)

        self.create_button(
            buttons,
            "← BACK",
            self.dashboard,
            self.dark,
            15
        ).grid(row=0, column=2, padx=10)

    # ========================================================
    # PROGRESS
    # ========================================================

    def progress_screen(self):

        self.clear_window()

        self.header(
            "📊 Progress Dashboard",
            "Track your learning performance"
        )

        total_notes = self.cursor.execute(
            "SELECT COUNT(*) FROM notes"
        ).fetchone()[0]

        total_subjects = self.cursor.execute(
            "SELECT COUNT(*) FROM subjects"
        ).fetchone()[0]

        quiz_data = self.cursor.execute(
            """
            SELECT SUM(score), SUM(total)
            FROM quiz_results
            """
        ).fetchone()

        score = quiz_data[0] or 0
        total = quiz_data[1] or 0

        percentage = (
            (score / total) * 100
            if total else 0
        )

        cards = [
            ("📚", "Subjects", total_subjects),
            ("📝", "Notes", total_notes),
            ("❓", "Quiz Questions", total),
            ("🏆", "Quiz Accuracy",
             f"{percentage:.1f}%")
        ]

        frame = tk.Frame(
            self.root,
            bg=self.background
        )

        frame.pack(pady=50)

        for i, (icon, label, value) in enumerate(cards):

            card = tk.Frame(
                frame,
                bg=self.white,
                width=200,
                height=150
            )

            card.grid(
                row=0,
                column=i,
                padx=10
            )

            card.grid_propagate(False)

            tk.Label(
                card,
                text=icon,
                bg=self.white,
                font=("Arial", 30)
            ).pack(pady=10)

            tk.Label(
                card,
                text=label,
                bg=self.white,
                fg="#64748B",
                font=("Arial", 11)
            ).pack()

            tk.Label(
                card,
                text=str(value),
                bg=self.white,
                fg=self.primary,
                font=("Arial", 20, "bold")
            ).pack()

        self.create_button(
            self.root,
            "← BACK",
            self.dashboard,
            self.dark,
            18
        ).pack(pady=30)

    # ========================================================
    # AI RECOMMENDATIONS
    # ========================================================

    def recommendation_screen(self):

        self.clear_window()

        self.header(
            "🧠 AI Study Recommendations",
            "Personalized suggestions based on your activity"
        )

        total_notes = self.cursor.execute(
            "SELECT COUNT(*) FROM notes"
        ).fetchone()[0]

        total_subjects = self.cursor.execute(
            "SELECT COUNT(*) FROM subjects"
        ).fetchone()[0]

        quiz_data = self.cursor.execute(
            """
            SELECT SUM(score), SUM(total)
            FROM quiz_results
            """
        ).fetchone()

        score = quiz_data[0] or 0
        total = quiz_data[1] or 0

        if total > 0:
            accuracy = (score / total) * 100
        else:
            accuracy = 0

        recommendations = []

        if total_subjects == 0:
            recommendations.append(
                "📚 Add your subjects to organize your studies."
            )

        if total_notes < 3:
            recommendations.append(
                "📝 Create more study notes for better revision."
            )

        if total == 0:
            recommendations.append(
                "❓ Take a quiz to test your current knowledge."
            )

        elif accuracy < 60:
            recommendations.append(
                "🎯 Your quiz accuracy is below 60%. "
                "Review your notes and practice more questions."
            )

        elif accuracy < 80:
            recommendations.append(
                "📈 Your performance is improving. "
                "Keep practicing to reach 80%+."
            )

        else:
            recommendations.append(
                "🏆 Excellent quiz performance! "
                "Challenge yourself with harder topics."
            )

        recommendations.extend([
            "⏱️ Try studying in focused 25-minute sessions.",
            "🔄 Review difficult topics regularly.",
            "💡 Take short breaks between study sessions."
        ])

        box = tk.Frame(
            self.root,
            bg=self.white,
            padx=30,
            pady=25
        )

        box.pack(
            fill="both",
            expand=True,
            padx=60,
            pady=30
        )

        for recommendation in recommendations:

            tk.Label(
                box,
                text=recommendation,
                bg=self.white,
                fg=self.dark,
                font=("Arial", 13),
                anchor="w",
                justify="left",
                wraplength=750
            ).pack(
                fill="x",
                pady=12
            )

        self.create_button(
            self.root,
            "← BACK",
            self.dashboard,
            self.dark,
            18
        ).pack(pady=15)

    # ========================================================
    # CLOSE APPLICATION
    # ========================================================

    def close_application(self):

        self.connection.close()
        self.root.destroy()


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = StudyAssistant(root)

    root.mainloop()