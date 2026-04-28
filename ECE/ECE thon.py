import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# to run the code just type this in the terminal python index.py
# ---------------------------
# COLOR PALETTE
# ---------------------------
COLORS = {
    "bg_dark": "#0f172a",
    "bg_card": "#1e293b",
    "bg_input": "#334155",
    "accent_blue": "#3b82f6",
    "accent_green": "#10b981",
    "accent_purple": "#8b5cf6",
    "accent_orange": "#f97316",
    "accent_pink": "#ec4899",
    "text_primary": "#f8fafc",
    "text_secondary": "#94a3b8",
    "border": "#475569",
    "success": "#22c55e",
    "error": "#ef4444",
}
# ---------------------------
# MAIN WINDOW
# ---------------------------
root = tk.Tk()
root.title("⚡ Advance Mathematics")
root.geometry("1200x800")
root.configure(bg=COLORS["bg_dark"])
root.minsize(1000, 700)
# ---------------------------
# CUSTOM STYLES
# ---------------------------
style = ttk.Style()
style.theme_use("clam")
# Notebook styling
style.configure("TNotebook", background=COLORS["bg_dark"], borderwidth=0)
style.configure("TNotebook.Tab",
    background=COLORS["bg_card"],
    foreground=COLORS["text_secondary"],
    padding=[20, 12],
    font=("Segoe UI", 11, "bold")
)
style.map("TNotebook.Tab",
    background=[("selected", COLORS["accent_blue"])],
    foreground=[("selected", COLORS["text_primary"])]
)
# ---------------------------
# HELPER FUNCTIONS
# ---------------------------
def create_rounded_button(parent, text, command, color, width=18):
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg="white",
        font=("Segoe UI", 11, "bold"),
        width=width,
        relief="flat",
        cursor="hand2",
        activebackground=color,
        activeforeground="white",
        bd=0,
        pady=12
    )
    btn.bind("<Enter>", lambda e: btn.configure(bg=brighten_color(color)))
    btn.bind("<Leave>", lambda e: btn.configure(bg=color))
    return btn
def brighten_color(hex_color, factor=1.2):
    hex_color = hex_color.lstrip('#')
    rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    new_rgb = tuple(min(int(c * factor), 255) for c in rgb)
    return f"#{new_rgb[0]:02x}{new_rgb[1]:02x}{new_rgb[2]:02x}"
def create_entry(parent, width=8):
    entry = tk.Entry(
        parent,
        width=width,
        justify="center",
        font=("JetBrains Mono", 13),
        bg=COLORS["bg_input"],
        fg=COLORS["text_primary"],
        insertbackground=COLORS["text_primary"],
        relief="flat",
        bd=0,
        highlightthickness=2,
        highlightbackground=COLORS["border"],
        highlightcolor=COLORS["accent_blue"]
    )
    return entry
def create_label(parent, text, size=12, bold=False, color=None):
    weight = "bold" if bold else "normal"
    return tk.Label(
        parent,
        text=text,
        font=("Segoe UI", size, weight),
        bg=COLORS["bg_card"],
        fg=color or COLORS["text_primary"]
    )
def show_modal(title, content, color=COLORS["accent_blue"]):
    modal = tk.Toplevel(root)
    modal.title(title)
    modal.geometry("500x400")
    modal.configure(bg=COLORS["bg_dark"])
    modal.transient(root)
    modal.grab_set()
    
    # Center the modal
    modal.update_idletasks()
    x = root.winfo_x() + (root.winfo_width() - 500) // 2
    y = root.winfo_y() + (root.winfo_height() - 400) // 2
    modal.geometry(f"+{x}+{y}")
    # Header
    header = tk.Frame(modal, bg=color, height=50)
    header.pack(fill="x")
    header.pack_propagate(False)
    
    tk.Label(
        header,
        text=f"  {title}",
        font=("Segoe UI", 14, "bold"),
        bg=color,
        fg="white",
        anchor="w"
    ).pack(fill="x", pady=12, padx=15)
    # Content
    content_frame = tk.Frame(modal, bg=COLORS["bg_card"], padx=20, pady=20)
    content_frame.pack(fill="both", expand=True)
    text_widget = tk.Text(
        content_frame,
        font=("JetBrains Mono", 12),
        bg=COLORS["bg_input"],
        fg=COLORS["text_primary"],
        relief="flat",
        padx=15,
        pady=15,
        wrap="word"
    )
    text_widget.pack(fill="both", expand=True)
    text_widget.insert(tk.END, content)
    text_widget.config(state="disabled")
    # Close button
    btn_frame = tk.Frame(modal, bg=COLORS["bg_card"], pady=15)
    btn_frame.pack(fill="x")
    
    close_btn = create_rounded_button(btn_frame, "Close", modal.destroy, COLORS["error"], width=12)
    close_btn.pack()
# ---------------------------
# HEADER
# ---------------------------
header_frame = tk.Frame(root, bg=COLORS["bg_dark"], height=80)
header_frame.pack(fill="x", pady=(0, 10))
# Logo and title container
title_container = tk.Frame(header_frame, bg=COLORS["bg_dark"])
title_container.pack(pady=15)
# Gradient-like effect with multiple labels
tk.Label(
    title_container,
    text="⚡",
    font=("Segoe UI", 28),
    bg=COLORS["bg_dark"],
    fg=COLORS["accent_orange"]
).pack(side="left", padx=(0, 10))
tk.Label(
    title_container,
    text="ECE",
    font=("Segoe UI", 24, "bold"),
    bg=COLORS["bg_dark"],
    fg=COLORS["accent_blue"]
).pack(side="left")
tk.Label(
    title_container,
    text="AMAZING",
    font=("Segoe UI", 24, "bold"),
    bg=COLORS["bg_dark"],
    fg=COLORS["accent_purple"]
).pack(side="left", padx=(8, 0))
tk.Label(
    title_container,
    text="GRACE",
    font=("Segoe UI", 24, "bold"),
    bg=COLORS["bg_dark"],
    fg=COLORS["accent_green"]
).pack(side="left", padx=(8, 0))
# Subtitle
tk.Label(
    header_frame,
    text="Linear Algebra • Complex Numbers • Fourier Series • Laplace Transforms",
    font=("Segoe UI", 10),
    bg=COLORS["bg_dark"],
    fg=COLORS["text_secondary"]
).pack()
# ---------------------------
# TABS
# ---------------------------
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=(10, 20))
# =====================================================
# TAB 1: LINEAR ALGEBRA
# =====================================================
tab1 = tk.Frame(notebook, bg=COLORS["bg_card"])
notebook.add(tab1, text="  📐 Linear Algebra  ")
matrix_entries = []
vector_entries = []
# Main container with padding
main_container = tk.Frame(tab1, bg=COLORS["bg_card"], padx=40, pady=30)
main_container.pack(fill="both", expand=True)
# Left panel - Matrix input
left_panel = tk.Frame(main_container, bg=COLORS["bg_card"])
left_panel.pack(side="left", fill="both", expand=True)
# Matrix section
matrix_section = tk.Frame(left_panel, bg=COLORS["bg_card"])
matrix_section.pack(pady=20)
create_label(matrix_section, "Matrix A", size=14, bold=True, color=COLORS["accent_blue"]).pack(pady=(0, 15))
matrix_frame = tk.Frame(matrix_section, bg=COLORS["bg_card"], padx=20, pady=20)
matrix_frame.pack()
# Add bracket visualization
tk.Label(matrix_frame, text="[", font=("Segoe UI", 40), bg=COLORS["bg_card"], fg=COLORS["text_secondary"]).grid(row=0, column=0, rowspan=2)
rows, cols = 2, 2
for i in range(rows):
    row = []
    for j in range(cols):
        e = create_entry(matrix_frame)
        e.grid(row=i, column=j+1, padx=8, pady=8)
        row.append(e)
    matrix_entries.append(row)
tk.Label(matrix_frame, text="]", font=("Segoe UI", 40), bg=COLORS["bg_card"], fg=COLORS["text_secondary"]).grid(row=0, column=cols+1, rowspan=2)
# Vector section
vector_section = tk.Frame(left_panel, bg=COLORS["bg_card"])
vector_section.pack(pady=20)
create_label(vector_section, "Vector b", size=14, bold=True, color=COLORS["accent_green"]).pack(pady=(0, 15))
vector_frame = tk.Frame(vector_section, bg=COLORS["bg_card"], padx=20, pady=20)
vector_frame.pack()
tk.Label(vector_frame, text="[", font=("Segoe UI", 40), bg=COLORS["bg_card"], fg=COLORS["text_secondary"]).grid(row=0, column=0, rowspan=2)
for i in range(rows):
    e = create_entry(vector_frame)
    e.grid(row=i, column=1, padx=8, pady=8)
    vector_entries.append(e)
tk.Label(vector_frame, text="]", font=("Segoe UI", 40), bg=COLORS["bg_card"], fg=COLORS["text_secondary"]).grid(row=0, column=2, rowspan=2)
# Functions

def get_matrix():
    return np.array([[float(matrix_entries[i][j].get()) for j in range(cols)] for i in range(rows)])
def get_vector():
    return np.array([float(vector_entries[i].get()) for i in range(rows)])

def solve_linear():
    try:
        A = get_matrix()
        b = get_vector()
        x = np.linalg.solve(A, b)
        eigvals, eigvecs = np.linalg.eig(A)
        det = np.linalg.det(A)
        result = f"Solution x:\n{np.array2string(x, precision=4)}\n\n"
        result += f"Eigenvalues:\n{np.array2string(eigvals, precision=4)}\n\n"
        result += f"Determinant:\n{det:.4f}"
        show_modal("Linear Algebra Results", result, COLORS["accent_blue"])
        # Modern plot
        plt.style.use('dark_background')
        fig, ax = plt.subplots(figsize=(6, 5))
        fig.patch.set_facecolor('#1e293b')
        ax.set_facecolor('#1e293b')
        
        ax.scatter(eigvals.real, eigvals.imag, s=200, c=[COLORS["accent_blue"], COLORS["accent_purple"]], 
                   edgecolors='white', linewidth=2, zorder=5)
        ax.axhline(y=0, color='#475569', linestyle='-', linewidth=0.5)
        ax.axvline(x=0, color='#475569', linestyle='-', linewidth=0.5)
        ax.set_title("Eigenvalues in Complex Plane", fontsize=14, color='white', pad=15)
        ax.set_xlabel("Real", fontsize=11, color='#94a3b8')
        ax.set_ylabel("Imaginary", fontsize=11, color='#94a3b8')
        ax.grid(True, alpha=0.2)
        ax.tick_params(colors='#94a3b8')
        
        plt.tight_layout()
        plt.show()
    except Exception as e:
        messagebox.showerror("Error", str(e))
# Buttons panel
btn_panel = tk.Frame(left_panel, bg=COLORS["bg_card"])
btn_panel.pack(pady=30)
create_rounded_button(btn_panel, "🧮 Solve Ax = b", solve_linear, COLORS["accent_green"]).pack(side="left", padx=10)
create_rounded_button(btn_panel, "📊 Determinant",
    lambda: show_modal("Determinant", f"det(A) = {np.linalg.det(get_matrix()):.6f}", COLORS["accent_blue"]),
    COLORS["accent_blue"]
).pack(side="left", padx=10)
# =====================================================
# TAB 2: COMPLEX NUMBERS
# =====================================================
tab2 = tk.Frame(notebook, bg=COLORS["bg_card"])
notebook.add(tab2, text="  🔢 Complex Numbers  ")
complex_container = tk.Frame(tab2, bg=COLORS["bg_card"], padx=40, pady=40)
complex_container.pack(fill="both", expand=True)
# Title
create_label(complex_container, "Complex Number Calculator", size=18, bold=True, color=COLORS["accent_orange"]).pack(pady=(20, 10))
create_label(complex_container, "Enter expressions using 'j' for imaginary unit", size=10, color=COLORS["text_secondary"]).pack(pady=(0, 30))
# Input card
input_card = tk.Frame(complex_container, bg=COLORS["bg_input"], padx=30, pady=25)
input_card.pack(fill="x", padx=100)
create_label(input_card, "Expression", size=11, color=COLORS["text_secondary"]).pack(anchor="w")
input_card.configure(bg=COLORS["bg_input"])
complex_entry = tk.Entry(
    input_card,
    width=50,
    font=("JetBrains Mono", 14),
    bg=COLORS["bg_card"],
    fg=COLORS["text_primary"],
    insertbackground=COLORS["text_primary"],
    relief="flat",
    bd=0
)
complex_entry.pack(fill="x", pady=(8, 0), ipady=10)
complex_entry.insert(0, "(2+3j) * (1-4j)")
# Examples
examples_frame = tk.Frame(complex_container, bg=COLORS["bg_card"])
examples_frame.pack(pady=20)
create_label(examples_frame, "Examples: ", size=10, color=COLORS["text_secondary"]).pack(side="left")
for ex in ["(2+3j)*(1-4j)", "abs(3+4j)", "(1+1j)**4"]:
    tk.Label(
        examples_frame,
        text=ex,
        font=("JetBrains Mono", 10),
        bg=COLORS["bg_input"],
        fg=COLORS["accent_orange"],
        padx=10,
        pady=5
    ).pack(side="left", padx=5)
def solve_complex():
    try:
        expr = complex_entry.get()
        result = eval(expr)
        
        if isinstance(result, complex):
            output = f"Result: {result}\n\n"
            output += f"Real part: {result.real}\n"
            output += f"Imaginary part: {result.imag}\n"
            output += f"Magnitude: {abs(result):.6f}\n"
            output += f"Phase: {np.angle(result, deg=True):.2f}°"
        else:
            output = f"Result: {result}"
        
        show_modal("Complex Number Result", output, COLORS["accent_orange"])
    except Exception as e:
        messagebox.showerror("Error", str(e))
create_rounded_button(complex_container, "⚡ Compute", solve_complex, COLORS["accent_orange"], width=20).pack(pady=30)
# =====================================================
# TAB 3: FOURIER SERIES
# =====================================================
tab3 = tk.Frame(notebook, bg=COLORS["bg_card"])
notebook.add(tab3, text="  〰️ Fourier Series  ")
fourier_container = tk.Frame(tab3, bg=COLORS["bg_card"], padx=40, pady=40)
fourier_container.pack(fill="both", expand=True)
create_label(fourier_container, "Fourier Series Expansion", size=18, bold=True, color=COLORS["accent_purple"]).pack(pady=(20, 10))
create_label(fourier_container, "Compute truncated Fourier series on [-π, π]", size=10, color=COLORS["text_secondary"]).pack(pady=(0, 30))
# Input card
fourier_card = tk.Frame(fourier_container, bg=COLORS["bg_input"], padx=30, pady=25)
fourier_card.pack(fill="x", padx=100)
fourier_card.configure(bg=COLORS["bg_input"])
create_label(fourier_card, "f(x) = ", size=11, color=COLORS["text_secondary"]).pack(anchor="w")
fourier_card.children[list(fourier_card.children.keys())[0]].configure(bg=COLORS["bg_input"])
fourier_entry = tk.Entry(
    fourier_card,
    width=50,
    font=("JetBrains Mono", 14),
    bg=COLORS["bg_card"],
    fg=COLORS["text_primary"],
    insertbackground=COLORS["text_primary"],
    relief="flat",
    bd=0
)
fourier_entry.pack(fill="x", pady=(8, 0), ipady=10)
fourier_entry.insert(0, "x**2")
# Examples
fourier_examples = tk.Frame(fourier_container, bg=COLORS["bg_card"])
fourier_examples.pack(pady=20)
create_label(fourier_examples, "Examples: ", size=10, color=COLORS["text_secondary"]).pack(side="left")
for ex in ["x", "x**2", "sin(x)", "abs(x)"]:
    tk.Label(
        fourier_examples,
        text=ex,
        font=("JetBrains Mono", 10),
        bg=COLORS["bg_input"],
        fg=COLORS["accent_purple"],
        padx=10,
        pady=5
    ).pack(side="left", padx=5)
def compute_fourier():
    try:
        x = sp.symbols('x')
        f = sp.sympify(fourier_entry.get())
        series = sp.fourier_series(f, (x, -sp.pi, sp.pi)).truncate(5)
        show_modal("Fourier Series Result", f"f(x) = {fourier_entry.get()}\n\nFourier Series (5 terms):\n\n{sp.pretty(series)}", COLORS["accent_purple"])
    except Exception as e:
        messagebox.showerror("Error", str(e))
create_rounded_button(fourier_container, "〰️ Compute Series", compute_fourier, COLORS["accent_purple"], width=20).pack(pady=30)
# =====================================================
# TAB 4: LAPLACE TRANSFORMS
# =====================================================
tab4 = tk.Frame(notebook, bg=COLORS["bg_card"])
notebook.add(tab4, text="  🔄 Laplace Transform  ")
laplace_container = tk.Frame(tab4, bg=COLORS["bg_card"], padx=40, pady=40)
laplace_container.pack(fill="both", expand=True)
create_label(laplace_container, "Laplace Transform Calculator", size=18, bold=True, color=COLORS["accent_pink"]).pack(pady=(20, 10))
create_label(laplace_container, "Compute ℒ{f(t)} and its inverse", size=10, color=COLORS["text_secondary"]).pack(pady=(0, 30))
# Input card
laplace_card = tk.Frame(laplace_container, bg=COLORS["bg_input"], padx=30, pady=25)
laplace_card.pack(fill="x", padx=100)
laplace_card.configure(bg=COLORS["bg_input"])
create_label(laplace_card, "f(t) = ", size=11, color=COLORS["text_secondary"]).pack(anchor="w")
laplace_card.children[list(laplace_card.children.keys())[0]].configure(bg=COLORS["bg_input"])
laplace_entry = tk.Entry(
    laplace_card,
    width=50,
    font=("JetBrains Mono", 14),
    bg=COLORS["bg_card"],
    fg=COLORS["text_primary"],
    insertbackground=COLORS["text_primary"],
    relief="flat",
    bd=0
)
laplace_entry.pack(fill="x", pady=(8, 0), ipady=10)
laplace_entry.insert(0, "exp(-t)*sin(t)")
# Examples
laplace_examples = tk.Frame(laplace_container, bg=COLORS["bg_card"])
laplace_examples.pack(pady=20)
create_label(laplace_examples, "Examples: ", size=10, color=COLORS["text_secondary"]).pack(side="left")
for ex in ["t**2", "exp(-t)", "sin(t)", "t*exp(-t)"]:
    tk.Label(
        laplace_examples,
        text=ex,
        font=("JetBrains Mono", 10),
        bg=COLORS["bg_input"],
        fg=COLORS["accent_pink"],
        padx=10,
        pady=5
    ).pack(side="left", padx=5)
def compute_laplace():
    try:
        t, s = sp.symbols('t s')
        f = sp.sympify(laplace_entry.get())
        L = sp.laplace_transform(f, t, s)
        inv = sp.inverse_laplace_transform(L[0], s, t)
        result = f"f(t) = {laplace_entry.get()}\n\n"
        result += f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
        result += f"ℒ{{f(t)}} = F(s):\n{sp.pretty(L[0])}\n\n"
        result += f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
        result += f"ℒ⁻¹{{F(s)}}:\n{sp.pretty(inv)}"
        show_modal("Laplace Transform Result", result, COLORS["accent_pink"])
    except Exception as e:
        messagebox.showerror("Error", str(e))
create_rounded_button(laplace_container, "🔄 Compute Transform", compute_laplace, COLORS["accent_pink"], width=22).pack(pady=30)
# ---------------------------
# FOOTER
# ---------------------------
footer = tk.Frame(root, bg=COLORS["bg_dark"], height=30)
footer.pack(fill="x", side="bottom")
tk.Label(
    footer,
    text="Built with Python • NumPy • SymPy • Matplotlib",
    font=("Segoe UI", 9),
    bg=COLORS["bg_dark"],
    fg=COLORS["text_secondary"]
).pack(pady=8)
# ---------------------------
# RUN
# ---------------------------
root.mainloop()