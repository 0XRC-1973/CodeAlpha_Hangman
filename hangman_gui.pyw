import random
import threading
import tkinter as tk
from tkinter import messagebox

try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False

# Words categorized by Difficulty Levels (5 unique words per level)
LEVEL_DATA = {
    "Easy": {
        "lives": 6,
        "color": "#3fb950",
        "bonus": 10,
        "words": {
            "python": "A popular programming language named after a comedy group (and a snake).",
            "coding": "The process of writing instructions for a computer to execute.",
            "intern": "A student or trainee working to gain real-world work experience.",
            "system": "A set of connected components or software working together.",
            "github": "A cloud platform where developers host and manage their Git repositories.",
        },
    },
    "Medium": {
        "lives": 6,
        "color": "#d29922",
        "bonus": 20,
        "words": {
            "backend": "The server-side logic and database layer of a web application.",
            "network": "Interconnected computers sharing data and resources.",
            "compile": "Translating human-readable source code into machine code.",
            "runtime": "The period during which a computer program is executing.",
            "boolean": "A data type that has only two possible values: True or False.",
        },
    },
    "Hard": {
        "lives": 5,
        "color": "#f85149",
        "bonus": 30,
        "words": {
            "algorithm": "A step-by-step procedure or formula for solving a problem.",
            "framework": "A pre-built software structure used to develop applications faster.",
            "encryption": "Converting plain data into unreadable cipher text for security.",
            "deployment": "Making a software application live and available for users.",
            "repository": "A central storage location for version-controlled project files.",
        },
    },
}


class HangmanApp:

    def __init__(self, root):
        self.root = root
        self.root.title("HANGMAN // Pro Edition")
        try:
            self.root.iconbitmap("hangman.ico")
        except Exception:
            pass
        self.root.geometry("800x635")
        self.root.resizable(False, False)
        self.root.configure(bg="#0d1117")

        self.center_window(800, 635)

        # Colors (Dark Mode Aesthetic)
        self.bg_main = "#0d1117"
        self.bg_card = "#161b22"
        self.border_col = "#30363d"
        self.accent_cyan = "#58a6ff"
        self.accent_green = "#3fb950"
        self.accent_red = "#f85149"
        self.accent_amber = "#d29922"
        self.accent_purple = "#bc8cff"
        self.text_primary = "#f0f6fc"
        self.text_muted = "#8b949e"

        # Game & Sound State
        self.current_level = "Easy"
        self.remaining_words = []
        self.score = 0
        self.best_score = 0
        self.streak = 0
        self.sound_enabled = True

        # Start with Loading Screen
        self.show_loading_screen()

    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    # ================= SOUND ENGINE (NON-BLOCKING WINSOUND) =================
    def play_sound(self, effect):
        if not self.sound_enabled or not HAS_WINSOUND:
            return

        def _worker():
            try:
                if effect == "correct":
                    winsound.Beep(880, 90)
                elif effect == "wrong":
                    winsound.Beep(240, 160)
                elif effect == "hint":
                    winsound.Beep(660, 80)
                    winsound.Beep(990, 110)
                elif effect == "win":
                    for freq, dur in [(523, 90), (659, 90), (784, 90), (1046, 200)]:
                        winsound.Beep(freq, dur)
                elif effect == "lose":
                    for freq, dur in [(400, 140), (320, 140), (220, 260)]:
                        winsound.Beep(freq, dur)
                elif effect == "click":
                    winsound.Beep(600, 45)
            except Exception:
                pass

        threading.Thread(target=_worker, daemon=True).start()

    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        if self.sound_enabled:
            self.sound_btn.config(text="🔊 SFX: ON", fg=self.accent_cyan)
            self.play_sound("click")
        else:
            self.sound_btn.config(text="🔇 SFX: OFF", fg=self.text_muted)

    # ================= 1. LOADING / SPLASH SCREEN =================
    def show_loading_screen(self):
        self.loading_frame = tk.Frame(self.root, bg=self.bg_main)
        self.loading_frame.pack(fill="both", expand=True)

        tk.Label(
            self.loading_frame,
            text="⚡ HANGMAN",
            font=("Segoe UI", 36, "bold"),
            fg=self.accent_cyan,
            bg=self.bg_main,
        ).pack(pady=(195, 5))

        tk.Label(
            self.loading_frame,
            text="PRO EDITION  •  AUDIO + MULTI-LEVEL ENGINE",
            font=("Consolas", 11, "bold"),
            fg=self.text_muted,
            bg=self.bg_main,
        ).pack(pady=(0, 35))

        bar_bg = tk.Canvas(
            self.loading_frame,
            width=360,
            height=10,
            bg=self.bg_card,
            highlightthickness=1,
            highlightbackground=self.border_col,
        )
        bar_bg.pack()
        self.progress_fill = bar_bg.create_rectangle(
            0, 0, 0, 10, fill=self.accent_cyan, outline=""
        )

        self.loading_status = tk.Label(
            self.loading_frame,
            text="Initializing audio & word pools... 0%",
            font=("Consolas", 10),
            fg=self.text_muted,
            bg=self.bg_main,
        )
        self.loading_status.pack(pady=12)

        self.animate_loading(bar_bg, 0)

    def animate_loading(self, canvas, progress):
        if progress <= 100:
            fill_width = int((progress / 100) * 360)
            canvas.coords(self.progress_fill, 0, 0, fill_width, 10)
            self.loading_status.config(
                text=f"Loading game modules... {progress}%"
            )
            self.root.after(15, self.animate_loading, canvas, progress + 2)
        else:
            self.loading_frame.destroy()
            self.setup_game_ui()
            self.play_sound("hint")
            self.switch_level("Easy")

    # ================= 2. MAIN GAME INTERFACE =================
    def setup_game_ui(self):
        # Top Header Bar
        header = tk.Frame(
            self.root,
            bg=self.bg_card,
            height=60,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        header.pack(fill="x", padx=18, pady=(15, 8))
        header.pack_propagate(False)

        tk.Label(
            header,
            text="🎯 HANGMAN",
            font=("Segoe UI", 15, "bold"),
            fg=self.text_primary,
            bg=self.bg_card,
        ).pack(side="left", padx=14)

        self.score_label = tk.Label(
            header,
            text="🏆 Score: 0",
            font=("Segoe UI", 11, "bold"),
            fg=self.accent_amber,
            bg=self.bg_card,
        )
        self.score_label.pack(side="left", padx=10)

        self.best_label = tk.Label(
            header,
            text="⭐ Best: 0",
            font=("Segoe UI", 10, "bold"),
            fg=self.accent_purple,
            bg=self.bg_card,
        )
        self.best_label.pack(side="left", padx=8)

        self.streak_label = tk.Label(
            header,
            text="🔥 Streak: 0",
            font=("Segoe UI", 10, "bold"),
            fg=self.accent_cyan,
            bg=self.bg_card,
        )
        self.streak_label.pack(side="left", padx=8)

        self.lives_label = tk.Label(
            header,
            text="❤️ Lives: 6 / 6",
            font=("Segoe UI", 11, "bold"),
            fg=self.accent_green,
            bg=self.bg_card,
        )
        self.lives_label.pack(side="right", padx=14)

        # Level & Controls Bar
        level_bar = tk.Frame(self.root, bg=self.bg_main)
        level_bar.pack(fill="x", padx=18, pady=(2, 8))

        tk.Label(
            level_bar,
            text="LEVEL:",
            font=("Consolas", 10, "bold"),
            fg=self.text_muted,
            bg=self.bg_main,
        ).pack(side="left", padx=(2, 8))

        self.level_buttons = {}
        for lvl_name in ["Easy", "Medium", "Hard"]:
            btn = tk.Button(
                level_bar,
                text=lvl_name.upper(),
                font=("Consolas", 10, "bold"),
                bg=self.bg_card,
                fg=self.text_muted,
                activebackground="#30363d",
                relief="flat",
                padx=14,
                pady=4,
                cursor="hand2",
                command=lambda l=lvl_name: self.switch_level(l),
            )
            btn.pack(side="left", padx=4)
            self.level_buttons[lvl_name] = btn

        # Sound Toggle Button on right of level bar
        self.sound_btn = tk.Button(
            level_bar,
            text="🔊 SFX: ON",
            font=("Consolas", 10, "bold"),
            bg=self.bg_card,
            fg=self.accent_cyan,
            activebackground="#30363d",
            relief="flat",
            padx=12,
            pady=4,
            cursor="hand2",
            command=self.toggle_sound,
        )
        self.sound_btn.pack(side="right", padx=2)

        self.pool_label = tk.Label(
            level_bar,
            text="Pool: 5/5 left",
            font=("Consolas", 10, "bold"),
            fg=self.text_muted,
            bg=self.bg_main,
        )
        self.pool_label.pack(side="right", padx=14)

        # Middle Content Area
        middle = tk.Frame(self.root, bg=self.bg_main)
        middle.pack(fill="both", expand=True, padx=18, pady=4)

        # Left Card: Hangman Drawing Canvas
        canvas_card = tk.Frame(
            middle,
            bg=self.bg_card,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        canvas_card.pack(side="left", fill="y", padx=(0, 10))

        self.canvas = tk.Canvas(
            canvas_card,
            width=230,
            height=250,
            bg=self.bg_card,
            highlightthickness=0,
        )
        self.canvas.pack(padx=10, pady=10)

        # Right Card: Word Display & Hint Box
        right_card = tk.Frame(
            middle,
            bg=self.bg_card,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        right_card.pack(side="right", fill="both", expand=True)

        self.level_badge = tk.Label(
            right_card,
            text="LEVEL: EASY",
            font=("Consolas", 10, "bold"),
            fg=self.accent_green,
            bg=self.bg_card,
        )
        self.level_badge.pack(pady=(20, 6))

        self.word_label = tk.Label(
            right_card,
            text="_ _ _ _ _ _",
            font=("Consolas", 28, "bold"),
            fg=self.accent_cyan,
            bg=self.bg_card,
        )
        self.word_label.pack(pady=10)

        self.hint_label = tk.Label(
            right_card,
            text="Need a clue? Click the Hint button below.",
            font=("Segoe UI", 10, "italic"),
            fg=self.text_muted,
            bg=self.bg_card,
            wraplength=440,
            justify="center",
        )
        self.hint_label.pack(pady=(8, 15), padx=15)

        # Action Buttons Row
        btn_row = tk.Frame(right_card, bg=self.bg_card)
        btn_row.pack(pady=5)

        self.hint_btn = tk.Button(
            btn_row,
            text="💡 Show Hint (-1 Life)",
            font=("Segoe UI", 10, "bold"),
            bg="#21262d",
            fg=self.accent_amber,
            activebackground="#30363d",
            activeforeground=self.accent_amber,
            relief="flat",
            padx=14,
            pady=6,
            cursor="hand2",
            command=self.use_hint,
        )
        self.hint_btn.pack(side="left", padx=6)

        self.next_btn = tk.Button(
            btn_row,
            text="⏭️ Skip / Next Word",
            font=("Segoe UI", 10, "bold"),
            bg="#21262d",
            fg=self.text_primary,
            activebackground="#30363d",
            activeforeground=self.text_primary,
            relief="flat",
            padx=14,
            pady=6,
            cursor="hand2",
            command=self.skip_word,
        )
        self.next_btn.pack(side="left", padx=6)

        # Bottom Card: On-Screen Alphabet Keyboard
        kb_frame = tk.Frame(
            self.root,
            bg=self.bg_card,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        kb_frame.pack(fill="x", padx=18, pady=(8, 18))

        self.key_buttons = {}
        rows = ["ABCDEFGHI", "JKLMNOPQR", "STUVWXYZ"]

        for r_idx, row_letters in enumerate(rows):
            row_container = tk.Frame(kb_frame, bg=self.bg_card)
            row_container.pack(pady=4 if r_idx != 0 else (12, 4))
            if r_idx == 2:
                row_container.pack_configure(pady=(4, 12))

            for letter in row_letters:
                btn = tk.Button(
                    row_container,
                    text=letter,
                    width=4,
                    height=1,
                    font=("Consolas", 11, "bold"),
                    bg="#21262d",
                    fg=self.text_primary,
                    activebackground=self.accent_cyan,
                    activeforeground="#0d1117",
                    relief="flat",
                    cursor="hand2",
                    command=lambda l=letter.lower(): self.handle_guess(l),
                )
                btn.pack(side="left", padx=4)
                self.key_buttons[letter.lower()] = btn

        self.root.bind("<Key>", self.on_key_press)

    # ================= 3. SCORE & LEVEL ENGINE =================
    def update_score_ui(self, delta=0):
        self.score = max(0, self.score + delta)
        if self.score > self.best_score:
            self.best_score = self.score
        self.score_label.config(text=f"🏆 Score: {self.score}")
        self.best_label.config(text=f"⭐ Best: {self.best_score}")
        self.streak_label.config(text=f"🔥 Streak: {self.streak}")

    def switch_level(self, level_name):
        self.play_sound("click")
        self.current_level = level_name
        lvl_info = LEVEL_DATA[level_name]

        for name, btn in self.level_buttons.items():
            if name == level_name:
                btn.config(bg=lvl_info["color"], fg="#0d1117")
            else:
                btn.config(bg=self.bg_card, fg=self.text_muted)

        self.refill_word_pool()
        self.start_new_word()

    def refill_word_pool(self):
        words = list(LEVEL_DATA[self.current_level]["words"].keys())
        random.shuffle(words)
        self.remaining_words = words

    def skip_word(self):
        self.play_sound("click")
        self.streak = 0
        self.update_score_ui(0)
        self.start_new_word()

    def start_new_word(self):
        lvl_info = LEVEL_DATA[self.current_level]
        total_words = len(lvl_info["words"])

        if not self.remaining_words:
            messagebox.showinfo(
                f"{self.current_level} Level Completed! 🌟",
                f"You've played all {total_words} unique words in {self.current_level} level!\nShuffling a fresh round...",
            )
            self.refill_word_pool()

        self.secret_word = self.remaining_words.pop()
        self.current_hint = lvl_info["words"][self.secret_word]
        self.max_lives = lvl_info["lives"]
        self.lives = self.max_lives
        self.guessed_letters = set()
        self.hint_used = False
        self.game_over = False

        remaining_count = len(self.remaining_words) + 1
        self.pool_label.config(
            text=f"Pool: {remaining_count}/{total_words} left"
        )
        self.level_badge.config(
            text=f"LEVEL: {self.current_level.upper()}", fg=lvl_info["color"]
        )
        self.word_label.config(fg=self.accent_cyan)
        self.update_word_display()
        self.update_lives_display()

        self.hint_label.config(
            text="Need a clue? Click the Hint button below.",
            fg=self.text_muted,
        )
        self.hint_btn.config(state="normal", text="💡 Show Hint (-1 Life)")

        for btn in self.key_buttons.values():
            btn.config(state="normal", bg="#21262d", fg=self.text_primary)

        self.draw_gallows()

    # ================= 4. DRAWING & GAME LOGIC =================
    def draw_gallows(self):
        self.canvas.delete("all")
        self.canvas.create_line(
            30, 225, 190, 225, width=3, fill=self.border_col
        )
        self.canvas.create_line(
            70, 225, 70, 30, width=3, fill=self.border_col
        )
        self.canvas.create_line(
            70, 30, 155, 30, width=3, fill=self.border_col
        )
        self.canvas.create_line(
            155, 30, 155, 58, width=2, fill=self.accent_amber
        )

    def draw_hangman_part(self, wrong_count):
        if self.max_lives == 5 and wrong_count >= 5:
            wrong_count = 6

        col = self.accent_red
        if wrong_count >= 1:
            self.canvas.create_oval(
                137, 58, 173, 94, width=3, outline=col
            )
        if wrong_count >= 2:
            self.canvas.create_line(
                155, 94, 155, 155, width=3, fill=col
            )
        if wrong_count >= 3:
            self.canvas.create_line(
                155, 110, 128, 138, width=3, fill=col
            )
        if wrong_count >= 4:
            self.canvas.create_line(
                155, 110, 182, 138, width=3, fill=col
            )
        if wrong_count >= 5:
            self.canvas.create_line(
                155, 155, 132, 195, width=3, fill=col
            )
        if wrong_count >= 6:
            self.canvas.create_line(
                155, 155, 178, 195, width=3, fill=col
            )

    def update_word_display(self):
        displayed = [
            letter.upper() if letter in self.guessed_letters else "_"
            for letter in self.secret_word
        ]
        self.word_label.config(text=" ".join(displayed))

    def update_lives_display(self):
        color = (
            self.accent_green
            if self.lives > 3
            else (self.accent_amber if self.lives > 1 else self.accent_red)
        )
        self.lives_label.config(
            text=f"❤️ Lives: {self.lives} / {self.max_lives}", fg=color
        )

    def use_hint(self):
        if self.game_over or self.hint_used:
            return

        if self.lives <= 1:
            self.play_sound("wrong")
            messagebox.showwarning(
                "Low Lives",
                "You need at least 2 lives to unlock a hint!",
            )
            return

        self.play_sound("hint")
        self.hint_used = True
        self.lives -= 1
        self.update_lives_display()
        self.draw_hangman_part(self.max_lives - self.lives)

        self.hint_label.config(
            text=f"💡 HINT: {self.current_hint}", fg=self.accent_amber
        )
        self.hint_btn.config(state="disabled", text="💡 Hint Used")

    def on_key_press(self, event):
        char = event.char.lower()
        if char.isalpha() and len(char) == 1:
            self.handle_guess(char)

    def handle_guess(self, letter):
        if self.game_over or letter in self.guessed_letters:
            return

        self.guessed_letters.add(letter)
        btn = self.key_buttons.get(letter)

        if letter in self.secret_word:
            self.play_sound("correct")
            if btn:
                btn.config(
                    state="disabled",
                    bg=self.accent_green,
                    disabledforeground="#0d1117",
                )
            self.update_word_display()
            # +2 points per correct letter
            self.update_score_ui(2)

            # Check Win Condition
            if all(ch in self.guessed_letters for ch in self.secret_word):
                self.game_over = True
                self.streak += 1
                base_bonus = LEVEL_DATA[self.current_level]["bonus"]
                streak_bonus = (self.streak - 1) * 5
                total_earned = base_bonus + streak_bonus
                self.update_score_ui(total_earned)
                self.play_sound("win")

                messagebox.showinfo(
                    "Victory! 🎉",
                    f"Word: '{self.secret_word.upper()}'\n"
                    f"Level Bonus: +{base_bonus} pts | Streak Bonus: +{streak_bonus} pts",
                )
                self.start_new_word()
        else:
            self.play_sound("wrong")
            if btn:
                btn.config(
                    state="disabled",
                    bg=self.accent_red,
                    disabledforeground="#0d1117",
                )
            self.lives -= 1
            self.update_lives_display()
            self.draw_hangman_part(self.max_lives - self.lives)

            # Check Loss Condition
            if self.lives == 0:
                self.game_over = True
                self.streak = 0
                self.update_score_ui(0)
                self.word_label.config(
                    text=" ".join(self.secret_word.upper()),
                    fg=self.accent_red,
                )
                self.play_sound("lose")

                messagebox.showerror(
                    "Game Over 💀",
                    f"Out of lives! The correct word was: '{self.secret_word.upper()}'",
                )
                self.start_new_word()


if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanApp(root)
    root.mainloop()