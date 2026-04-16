import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import inch
import os

# Database setup
def init_db():
    conn = sqlite3.connect('words.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS words (
                    id INTEGER PRIMARY KEY,
                    english TEXT UNIQUE,
                    pos TEXT,
                    chinese1 TEXT,
                    chinese2 TEXT
                )''')
    conn.commit()
    conn.close()

# Add words to database
def add_words(words_text):
    conn = sqlite3.connect('words.db')
    c = conn.cursor()
    lines = words_text.strip().split('\n')
    added = 0
    for line in lines:
        word = line.strip()
        if word:
            # For simplicity, assume word is just english, pos and chinese need to be added manually or from API
            # Here, I'll assume input is "english pos chinese1 chinese2"
            parts = word.split()
            if len(parts) >= 2:
                english = parts[0]
                pos = parts[1] if len(parts) > 1 else ''
                chinese1 = parts[2] if len(parts) > 2 else ''
                chinese2 = parts[3] if len(parts) > 3 else ''
                try:
                    c.execute("INSERT INTO words (english, pos, chinese1, chinese2) VALUES (?, ?, ?, ?)",
                              (english, pos, chinese1, chinese2))
                    added += 1
                except sqlite3.IntegrityError:
                    pass  # Word already exists
    conn.commit()
    conn.close()
    return added

# Get all words
def get_all_words():
    conn = sqlite3.connect('words.db')
    c = conn.cursor()
    c.execute("SELECT english, pos, chinese1, chinese2 FROM words")
    words = c.fetchall()
    conn.close()
    return words

# Generate PDF
def generate_pdf(selected_words):
    filename = "words.pdf"
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    for word in selected_words:
        english, pos, chinese1, chinese2 = word
        line = f"{english} ---- {pos}. {chinese1}"
        if chinese2:
            line += f", {chinese2}"
        p = Paragraph(line, styles['Normal'])
        story.append(p)
        story.append(Spacer(1, 0.2*inch))

    doc.build(story)
    return filename

# UI
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("English Words Manager")
        self.geometry("600x400")

        init_db()

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill='both')

        # Tab 1: Input Words
        self.input_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.input_tab, text="输入单词")

        self.input_text = scrolledtext.ScrolledText(self.input_tab, height=15)
        self.input_text.pack(pady=10, padx=10, fill='both', expand=True)

        self.add_button = tk.Button(self.input_tab, text="添加单词", command=self.add_words)
        self.add_button.pack(pady=5)

        # Tab 2: Query and Generate PDF
        self.query_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.query_tab, text="查询与生成PDF")

        self.query_button = tk.Button(self.query_tab, text="查询所有单词", command=self.load_words)
        self.query_button.pack(pady=5)

        self.words_listbox = tk.Listbox(self.query_tab, selectmode=tk.MULTIPLE, height=10)
        self.words_listbox.pack(pady=10, padx=10, fill='both', expand=True)

        self.generate_button = tk.Button(self.query_tab, text="生成PDF", command=self.generate_pdf)
        self.generate_button.pack(pady=5)

    def add_words(self):
        words_text = self.input_text.get("1.0", tk.END)
        added = add_words(words_text)
        messagebox.showinfo("成功", f"添加了 {added} 个单词")
        self.input_text.delete("1.0", tk.END)

    def load_words(self):
        self.words_listbox.delete(0, tk.END)
        words = get_all_words()
        for word in words:
            display = f"{word[0]} ({word[1]}) {word[2]}" + (f", {word[3]}" if word[3] else "")
            self.words_listbox.insert(tk.END, display)
        self.words_data = words  # Store for PDF generation

    def generate_pdf(self):
        selected_indices = self.words_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("警告", "请先选择单词")
            return
        selected_words = [self.words_data[i] for i in selected_indices]
        filename = generate_pdf(selected_words)
        messagebox.showinfo("成功", f"PDF生成: {filename}")
        os.startfile(filename)  # Open PDF

if __name__ == "__main__":
    app = App()
    app.mainloop()