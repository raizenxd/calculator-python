import tkinter as tk
from tkinter import ttk
import cmath
import math
import numpy as np
import sympy as sp

# ── Window dimensions ─────────────────────────────────────────────────────────
W, H = 1280, 720

# ── Color palette ─────────────────────────────────────────────────────────────
SKY    = "#29ABE2"
RAY    = "#55CCFF"
PURPLE = "#5C3E9E"
GREEN  = "#6DD820"
GRN_DK = "#3A8A00"
RED    = "#E84040"
RED_DK = "#A01010"
YELLOW = "#F5C518"
YEL_DK = "#B08800"
NAVY   = "#1B2A72"
WHITE  = "#FFFFFF"
CARD   = "#5ABDE8"


# ── Drawing helpers ───────────────────────────────────────────────────────────
def rr(cv, x1, y1, x2, y2, r=22, **kw):
    """Smooth rounded rectangle as a polygon."""
    p = [
        x1+r, y1,  x2-r, y1,
        x2,   y1,  x2,   y1+r,
        x2,   y2-r, x2,  y2,
        x2-r, y2,  x1+r, y2,
        x1,   y2,  x1,   y2-r,
        x1,   y1+r, x1,  y1,
        x1+r, y1,
    ]
    return cv.create_polygon(p, smooth=True, **kw)


def otxt(cv, x, y, text, font, fill=WHITE, ol=NAVY, ow=3, **kw):
    """Canvas text with a solid outline effect."""
    for dx in range(-ow, ow + 1):
        for dy in range(-ow, ow + 1):
            if dx or dy:
                cv.create_text(x + dx, y + dy, text=text, font=font, fill=ol, **kw)
    return cv.create_text(x, y, text=text, font=font, fill=fill, **kw)


def cbtn(cv, x1, y1, x2, y2, label, font, color, dark, cmd, r=20):
    """Canvas button with drop-shadow, body, label — all bound to cmd."""
    rr(cv, x1+4, y1+4, x2+4, y2+4, r=r, fill=dark, outline="")
    b = rr(cv, x1, y1, x2, y2, r=r, fill=color, outline="")
    t = cv.create_text((x1+x2)//2, (y1+y2)//2, text=label, font=font, fill=WHITE)
    for tag in (b, t):
        cv.tag_bind(tag, "<Button-1>", lambda e, c=cmd: c())
    return b, t


# ── App shell ─────────────────────────────────────────────────────────────────
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ECETHON")
        self.geometry(f"{W}x{H}")
        self.resizable(False, False)

        self._pages = {}
        for name, cls in [
            ("home",    HomePage),
            ("topics",  TopicsPage),
            ("complex", ComplexPage),
            ("linear",  LinearPage),
            ("fourier", FourierPage),
            ("laplace", LaplacePage),
        ]:
            p = cls(self)
            p.place(x=0, y=0, width=W, height=H)
            self._pages[name] = p

        self.go("home")

    def go(self, name):
        for p in self._pages.values():
            p.lower()
        self._pages[name].lift()


# ── Base page ─────────────────────────────────────────────────────────────────
class Page(tk.Frame):
    def __init__(self, app):
        super().__init__(app, width=W, height=H, bg=SKY)
        self._app = app

    def go(self, name):
        self._app.go(name)

    def _topbar(self, cv, back="home"):
        cbtn(cv, 30, 18, 180, 68, "BACK",
             ("OPTIVagRound-Bold", 20), RED, RED_DK, lambda: self.go(back), r=18)
        otxt(cv, W//2, 44, "ECETHON",
             ("OPTIVagRound-Bold", 26), fill=GREEN, ol=NAVY, ow=2)
        cbtn(cv, W-180, 18, W-30, 68, "HOME",
             ("OPTIVagRound-Bold", 20), YELLOW, YEL_DK, lambda: self.go("home"), r=18)

    @staticmethod
    def _purplebar(cv):
        cv.create_rectangle(0, H-70, W, H, fill=PURPLE, outline="")


# ── Home page ─────────────────────────────────────────────────────────────────
class HomePage(Page):
    def __init__(self, app):
        super().__init__(app)
        cv = tk.Canvas(self, width=W, height=H, bd=0, highlightthickness=0, bg=SKY)
        cv.place(x=0, y=0)
        self._draw(cv)

    def _draw(self, cv):
        cv.create_rectangle(0, 0, W, H, fill=SKY, outline="")

        # Stage spotlight rays from top-center
        cx = W // 2
        for ox, hw in [(0, 18), (110, 14), (-110, 14),
                       (225, 11), (-225, 11), (345, 9), (-345, 9)]:
            cv.create_polygon(
                cx+ox-hw,    0,
                cx+ox+hw,    0,
                cx+ox+hw*14, H*0.85,
                cx+ox-hw*14, H*0.85,
                fill=RAY, outline="",
            )

        self._purplebar(cv)

        # Main title
        otxt(cv, W//2, 235, "ECETHON",
             ("OPTIVagRound-Bold", 96), fill=GREEN, ol=NAVY, ow=7)

        # START button
        cbtn(cv, W//2-155, 400, W//2+155, 475, "START",
             ("OPTIVagRound-Bold", 30), GREEN, GRN_DK, lambda: self.go("topics"), r=30)

        # ABOUT / CREATOR in purple bar
        cbtn(cv, 120, H-62, 390, H-10, "ABOUT",
             ("OPTIVagRound-Bold", 22), RED, RED_DK, self._about, r=22)
        cbtn(cv, W-390, H-62, W-120, H-10, "CREATOR",
             ("OPTIVagRound-Bold", 22), YELLOW, YEL_DK, self._creator, r=22)

    # ── Modals ────────────────────────────────────────────────────────────────
    def _modal(self, title, body):
        w = tk.Toplevel(self)
        w.title(title)
        w.geometry("480x230")
        w.resizable(False, False)
        w.configure(bg=SKY)
        w.transient(self._app)
        w.grab_set()
        tk.Label(w, text=title, font=("OPTIVagRound-Bold", 26),
                 bg=SKY, fg=GREEN).pack(pady=(20, 6))
        tk.Label(w, text=body, font=("OPTIVagRound-Bold", 14),
                 bg=SKY, fg=WHITE, justify="center").pack()
        tk.Button(w, text="Close", font=("OPTIVagRound-Bold", 14),
                  bg=RED, fg=WHITE, relief="flat", padx=20, pady=6,
                  cursor="hand2", command=w.destroy).pack(pady=18)

    def _about(self):
        self._modal(
            "About ECETHON",
            "An interactive ECE mathematics tool.\n"
            "Topics: Complex Numbers, Linear Algebra,\n"
            "Fourier Series & Laplace Transforms.",
        )

    def _creator(self):
        self._modal(
            "Creator",
            "Developed by ECE Students\n"
            "Advanced Engineering Mathematics · 2026",
        )


# ── Topics page ───────────────────────────────────────────────────────────────
class TopicsPage(Page):
    _TOPICS = [
        ("Complex\nNumbers",   "complex",  GREEN,     GRN_DK),
        ("Linear\nAlgebra",    "linear",   "#8B5CF6", "#5B2CC0"),
        ("Fourier\nSeries",    "fourier",  "#F97316", "#C05010"),
        ("Laplace\nTransform", "laplace",  "#EC4899", "#A01060"),
    ]

    def __init__(self, app):
        super().__init__(app)
        cv = tk.Canvas(self, width=W, height=H, bd=0, highlightthickness=0, bg=SKY)
        cv.place(x=0, y=0)
        self._draw(cv)

    def _draw(self, cv):
        cv.create_rectangle(0, 0, W, H, fill=SKY, outline="")
        self._purplebar(cv)
        self._topbar(cv)

        otxt(cv, W//2, 148, "SELECT A TOPIC",
             ("OPTIVagRound-Bold", 44), fill=WHITE, ol=NAVY, ow=3)

        card_w, gap = 235, 38
        total = len(self._TOPICS) * card_w + (len(self._TOPICS) - 1) * gap
        sx = (W - total) // 2
        y1, y2 = 225, 450

        for i, (label, dest, color, dark) in enumerate(self._TOPICS):
            x1 = sx + i * (card_w + gap)
            x2 = x1 + card_w
            rr(cv, x1+5, y1+5, x2+5, y2+5, r=24, fill=dark, outline="")
            b = rr(cv, x1, y1, x2, y2, r=24, fill=color, outline="")
            t = cv.create_text((x1+x2)//2, (y1+y2)//2,
                               text=label, font=("OPTIVagRound-Bold", 22),
                               fill=WHITE, justify="center")
            for tag in (b, t):
                cv.tag_bind(tag, "<Button-1>", lambda e, d=dest: self.go(d))


# ── Complex Numbers page ──────────────────────────────────────────────────────
import re as _re

class ComplexPage(Page):

    def __init__(self, app):
        super().__init__(app)
        self.cv = tk.Canvas(self, width=W, height=H,
                            bd=0, highlightthickness=0, bg=SKY)
        self.cv.place(x=0, y=0)
        self._draw()

    def _draw(self):
        cv = self.cv
        cv.create_rectangle(0, 0, W, H, fill=SKY, outline="")
        self._purplebar(cv)
        self._topbar(cv, "topics")

        otxt(cv, W//2, 148, "COMPLEX NUMBERS",
             ("OPTIVagRound-Bold", 54), fill=WHITE, ol=NAVY, ow=4)

        cx = W // 2
        cw = 880
        x1 = cx - cw // 2
        x2 = cx + cw // 2

        # ── Input card ────────────────────────────────────────────────────────
        rr(cv, x1, 190, x2, 330, r=30, fill=CARD, outline="")

        cv.create_text(cx, 228, anchor="center",
                       font=("OPTIVagRound-Bold", 16), fill=NAVY,
                       text="Enter expression  (e.g.  (3+2j) + (11-7j)  or  (3+2j) * (1-4j))")

        self.expr = tk.Entry(self, width=52,
                             font=("OPTIVagRound-Bold", 20),
                             bg="#D6EEFA", fg=NAVY,
                             relief="flat", highlightthickness=2,
                             highlightbackground=NAVY,
                             insertbackground=NAVY,
                             justify="center")
        self.expr.place(x=x1+40, y=260, height=44, width=cw-80)
        self.expr.bind("<Return>", lambda e: self._calc())

        # ── Calculate button ──────────────────────────────────────────────────
        cbtn(cv, cx-130, 345, cx+130, 400, "CALCULATE",
             ("OPTIVagRound-Bold", 20), GREEN, GRN_DK, self._calc, r=24)

    # ── Calculation ───────────────────────────────────────────────────────────
    @staticmethod
    def _safe_eval(s):
        """Evaluate a complex arithmetic expression using a strict character whitelist."""
        s = s.strip().replace(" ", "").replace("i", "j").replace("I", "j")
        # Allow only digits, operators, parentheses, decimal point, and 'j'
        if not _re.fullmatch(r'[\d\+\-\*\/\(\)\.j]+', s):
            raise ValueError("Invalid characters in expression")
        return eval(s, {"__builtins__": {}}, {})  # noqa: S307

    def _calc(self):
        raw = self.expr.get()
        if not raw.strip():
            self._result_modal(error="⚠  Please enter an expression")
            return
        try:
            res = self._safe_eval(raw)
            if not isinstance(res, (int, float, complex)):
                raise ValueError
            res = complex(res)
        except ZeroDivisionError:
            self._result_modal(error="⚠  Division by zero")
            return
        except Exception:
            self._result_modal(error="⚠  Invalid expression\nExample: (3+2j) + (11-7j)")
            return

        r, i  = res.real, res.imag
        sign  = "+" if i >= 0 else "-"
        r_str = f"{r:g}{sign}{abs(i):g}j"
        mag   = abs(res)
        phase = math.degrees(cmath.phase(res))
        self._result_modal(r_str=r_str, r=r, i=i, mag=mag, phase=phase)

    # ── Result modal ──────────────────────────────────────────────────────────
    def _result_modal(self, *, r_str=None, r=None, i=None,
                      mag=None, phase=None, error=None):
        MW, MH = 540, 420
        m = tk.Toplevel(self)
        m.title("Result")
        m.geometry(f"{MW}x{MH}")
        m.resizable(False, False)
        m.configure(bg=SKY)
        m.transient(self._app)
        m.grab_set()

        # Center over main window
        m.update_idletasks()
        mx = self._app.winfo_x() + (W - MW) // 2
        my = self._app.winfo_y() + (H - MH) // 2
        m.geometry(f"+{mx}+{my}")

        cv = tk.Canvas(m, width=MW, height=MH,
                       bd=0, highlightthickness=0, bg=SKY)
        cv.place(x=0, y=0)

        # Header bar
        cv.create_rectangle(0, 0, MW, 64, fill=NAVY, outline="")
        otxt(cv, MW//2, 32, "RESULT", ("OPTIVagRound-Bold", 26),
             fill=GREEN, ol=NAVY, ow=3)

        if error:
            cv.create_text(MW//2, MH//2, text=error,
                           font=("OPTIVagRound-Bold", 18), fill=RED,
                           justify="center")
        else:
            # Result card
            rr(cv, 30, 80, MW-30, MH-70, r=24, fill=CARD, outline="")

            rows = [
                ("Result:",         f"({r_str})"),
                ("Real part:",      f"{r}"),
                ("Imaginary part:", f"{i}"),
                ("Magnitude:",      f"{mag:.6f}"),
                ("Phase:",          f"{phase:.2f}\u00b0"),
            ]
            lx, vx = 55, 280
            for idx, (label, value) in enumerate(rows):
                y = 118 + idx * 46
                cv.create_text(lx, y, anchor="w",
                               font=("OPTIVagRound-Bold", 17), fill=NAVY, text=label)
                cv.create_text(vx, y, anchor="w",
                               font=("OPTIVagRound-Bold", 17), fill=NAVY, text=value)
                if idx < len(rows) - 1:
                    cv.create_line(50, y+23, MW-50, y+23,
                                   fill="#90C8E8", width=1)

        # Close button
        cbtn(cv, MW//2-80, MH-58, MW//2+80, MH-12, "CLOSE",
             ("OPTIVagRound-Bold", 17), RED, RED_DK, m.destroy, r=20)


# ── Shared result-modal mixin ────────────────────────────────────────────────
def _show_modal(app, title, rows, error=None, hdr_color=NAVY):
    MW, MH = 580, 120 + (len(rows) * 46 if rows else 100) + 80
    MH = max(MH, 300)
    m = tk.Toplevel()
    m.title(title)
    m.geometry(f"{MW}x{MH}")
    m.resizable(False, False)
    m.configure(bg=SKY)
    m.transient(app)
    m.grab_set()
    m.update_idletasks()
    mx = app.winfo_x() + (W - MW) // 2
    my = app.winfo_y() + (H - MH) // 2
    m.geometry(f"+{mx}+{my}")
    cv = tk.Canvas(m, width=MW, height=MH, bd=0, highlightthickness=0, bg=SKY)
    cv.place(x=0, y=0)
    cv.create_rectangle(0, 0, MW, 64, fill=hdr_color, outline="")
    otxt(cv, MW//2, 32, title, ("OPTIVagRound-Bold", 22), fill=GREEN, ol=hdr_color, ow=3)
    if error:
        cv.create_text(MW//2, MH//2 - 20, text=error,
                       font=("OPTIVagRound-Bold", 16), fill=RED, justify="center")
    else:
        rr(cv, 24, 76, MW-24, MH-68, r=22, fill=CARD, outline="")
        lx, vx = 44, 260
        for idx, (label, value) in enumerate(rows):
            y = 108 + idx * 46
            cv.create_text(lx, y, anchor="w", font=("OPTIVagRound-Bold", 15),
                           fill=NAVY, text=label)
            cv.create_text(vx, y, anchor="w", font=("OPTIVagRound-Bold", 15),
                           fill=NAVY, text=value)
            if idx < len(rows) - 1:
                cv.create_line(40, y+22, MW-40, y+22, fill="#90C8E8", width=1)
    cbtn(cv, MW//2-80, MH-58, MW//2+80, MH-12, "CLOSE",
         ("OPTIVagRound-Bold", 16), RED, RED_DK, m.destroy, r=18)


# ── Linear Algebra page ───────────────────────────────────────────────────────
class LinearPage(Page):
    _PURPLE = "#8B5CF6"
    _PRPDK  = "#5B2CC0"
    _MAX    = 5
    _CELL_W = 88
    _CELL_H = 44
    _PAD    = 5

    def __init__(self, app):
        super().__init__(app)
        self.cv = tk.Canvas(self, width=W, height=H,
                            bd=0, highlightthickness=0, bg=SKY)
        self.cv.place(x=0, y=0)
        self._cellsA: list[list[tk.Entry]] = []
        self._cellsB: list[list[tk.Entry]] = []
        self._grid_frame_A = tk.Frame(self, bg="#3A6FA8")
        self._grid_frame_B = tk.Frame(self, bg="#3A6FA8")
        self._op_lbl_id = None
        self._draw_static()
        self._build_grids()

    # ── static chrome ─────────────────────────────────────────────────────────
    def _draw_static(self):
        cv = self.cv
        cv.create_rectangle(0, 0, W, H, fill=SKY, outline="")
        self._purplebar(cv)
        self._topbar(cv, "topics")

        # title
        otxt(cv, W//2, 105, "LINEAR ALGEBRA",
             ("OPTIVagRound-Bold", 46), fill=WHITE, ol=NAVY, ow=4)

        # ── control bar card ──────────────────────────────────────────────────
        rr(cv, 30, 128, W-30, 192, r=20, fill="#1B4F8A", outline="")

        # Operation label + combobox
        cv.create_text(52, 160, anchor="w",
                       font=("OPTIVagRound-Bold", 13), fill=WHITE, text="Operation:")
        ops = ["Addition (A+B)", "Subtraction (A-B)",
               "Multiplication (A×B)", "Division (A×B⁻¹)"]
        self.op_var = tk.StringVar(value=ops[0])
        self.op_cb  = ttk.Combobox(self, textvariable=self.op_var, values=ops,
                                   font=("OPTIVagRound-Bold", 13),
                                   state="readonly", width=22)
        self.op_cb.place(x=148, y=142, height=36)
        self.op_var.trace_add("write", lambda *_: self._build_grids())

        # A size spinboxes  (each spinbox widget ~68px wide at this font)
        cv.create_text(400, 160, anchor="w",
                       font=("OPTIVagRound-Bold", 13), fill=WHITE, text="A rows:")
        self.rA = tk.StringVar(value="2")
        self._spin(472, 142, self.rA)          # ends ~540
        cv.create_text(548, 160, anchor="w",
                       font=("OPTIVagRound-Bold", 13), fill=WHITE, text="cols:")
        self.cA = tk.StringVar(value="2")
        self._spin(602, 142, self.cA)          # ends ~670

        # B size spinboxes
        cv.create_text(686, 160, anchor="w",
                       font=("OPTIVagRound-Bold", 13), fill=WHITE, text="B rows:")
        self.rB = tk.StringVar(value="2")
        self._spin(758, 142, self.rB)          # ends ~826
        cv.create_text(834, 160, anchor="w",
                       font=("OPTIVagRound-Bold", 13), fill=WHITE, text="cols:")
        self.cB = tk.StringVar(value="2")
        self._spin(888, 142, self.cB)          # ends ~956

        # SET button
        cbtn(cv, 968, 138, 1072, 178, "SET",
             ("OPTIVagRound-Bold", 13), self._PURPLE, self._PRPDK,
             self._build_grids, r=14)

        # hint
        cv.create_text(W//2, 706, font=("OPTIVagRound-Bold", 11),
                       fill=WHITE, text="Supports complex numbers  e.g.  3+4j  or  2-1j")

        # CALCULATE button (fixed, always on top)
        cbtn(cv, W//2-140, 636, W//2+140, 686, "CALCULATE",
             ("OPTIVagRound-Bold", 20), self._PURPLE, self._PRPDK, self._calc, r=26)

    def _spin(self, x, y, var):
        sb = tk.Spinbox(self, from_=1, to=self._MAX, textvariable=var,
                        width=2, font=("OPTIVagRound-Bold", 14),
                        bg="#D6EEFA", fg=NAVY, relief="flat",
                        highlightthickness=1, highlightbackground=NAVY,
                        justify="center", state="readonly",
                        command=self._build_grids)
        sb.place(x=x, y=y, height=34)
        return sb

    # ── grid builder ──────────────────────────────────────────────────────────
    def _build_grids(self, *_):
        CW, CH, P = self._CELL_W, self._CELL_H, self._PAD

        ef = dict(font=("OPTIVagRound-Bold", 13), bg="white", fg=NAVY,
                  relief="flat", highlightthickness=2,
                  highlightbackground="#8B5CF6", insertbackground=NAVY,
                  justify="center", width=8)

        # ── labels on canvas ──────────────────────────────────────────────────
        if self._op_lbl_id:
            for _id in self._op_lbl_id:
                self.cv.delete(_id)
        ids = []
        rA = int(self.rA.get()); cA = int(self.cA.get())
        rB = int(self.rB.get()); cB = int(self.cB.get())
        gw_A = cA * (CW + P*2) + 20
        gw_B = cB * (CW + P*2) + 20
        A_LEFT  = 80
        B_RIGHT = W - 80
        B_LEFT  = B_RIGHT - gw_B
        B_LEFT  = max(B_LEFT, A_LEFT + gw_A + 120)  # at least 120px gap
        op_x    = (A_LEFT + gw_A + B_LEFT) // 2

        ids.append(self.cv.create_text(
            A_LEFT + 10, 204, anchor="w",
            font=("OPTIVagRound-Bold", 16), fill=NAVY, text="Matrix A"))
        ids.append(self.cv.create_text(
            B_LEFT + 10, 204, anchor="w",
            font=("OPTIVagRound-Bold", 16), fill=NAVY, text="Matrix B"))
        # operator symbol centred in the gap
        op = self.op_var.get()
        sym = {"Addition (A+B)": "+", "Subtraction (A-B)": "−",
               "Multiplication (A×B)": "×", "Division (A×B⁻¹)": "÷"}.get(op, "?")
        ids.append(self.cv.create_text(
            op_x, 370, font=("OPTIVagRound-Bold", 52), fill=NAVY, text=sym))
        self._op_lbl_id = ids

        TOP = 218

        # ── Matrix A ──────────────────────────────────────────────────────────
        self._grid_frame_A.destroy()
        self._grid_frame_A = tk.Frame(self, bg="#1B4F8A", padx=10, pady=10)
        self._cellsA = []
        for r in range(rA):
            row_e = []
            for c in range(cA):
                e = tk.Entry(self._grid_frame_A, **ef)
                e.insert(0, "0")
                e.grid(row=r, column=c, padx=P, pady=P, ipadx=3, ipady=5)
                row_e.append(e)
            self._cellsA.append(row_e)
        gh_A = rA * (CH + P*2) + 20
        self._grid_frame_A.place(x=A_LEFT, y=TOP)

        # ── Matrix B ──────────────────────────────────────────────────────────
        self._grid_frame_B.destroy()
        self._grid_frame_B = tk.Frame(self, bg="#1B4F8A", padx=10, pady=10)
        self._cellsB = []
        for r in range(rB):
            row_e = []
            for c in range(cB):
                e = tk.Entry(self._grid_frame_B, **ef)
                e.insert(0, "0")
                e.grid(row=r, column=c, padx=P, pady=P, ipadx=3, ipady=5)
                row_e.append(e)
            self._cellsB.append(row_e)
        gh_B = rB * (CH + P*2) + 20
        self._grid_frame_B.place(x=B_LEFT, y=TOP)

    # ── read grids → numpy (supports complex) ─────────────────────────────────
    @staticmethod
    def _parse_cell(s):
        s = s.strip().replace(" ", "").replace("i", "j") or "0"
        return complex(s)

    def _read_grid(self, cells):
        arr = np.array([[self._parse_cell(cells[r][c].get())
                         for c in range(len(cells[r]))]
                        for r in range(len(cells))], dtype=complex)
        if not np.any(arr.imag):
            return arr.real
        return arr

    # ── calculation ───────────────────────────────────────────────────────────
    def _calc(self):
        op = self.op_var.get()
        try:
            A = self._read_grid(self._cellsA)
            B = self._read_grid(self._cellsB)
        except Exception:
            _show_modal(self._app, "LINEAR ALGEBRA", [],
                        error="⚠  Invalid value in a cell", hdr_color=self._PRPDK)
            return

        def fmt(v):
            v = complex(v)
            if v.imag == 0:
                return f"{v.real:.4g}"
            sign = "+" if v.imag >= 0 else "-"
            return f"{v.real:.4g}{sign}{abs(v.imag):.4g}j"

        try:
            if op == "Addition (A+B)":
                C, title = A + B, "A + B"
            elif op == "Subtraction (A-B)":
                C, title = A - B, "A − B"
            elif op == "Multiplication (A×B)":
                C, title = A @ B, "A × B"
            elif op == "Division (A×B⁻¹)":
                C, title = A @ np.linalg.inv(B), "A × B⁻¹"
            else:
                return
            result_rows = [(f"Row {i+1}:", "  ".join(fmt(v) for v in r))
                           for i, r in enumerate(C)]
            _show_modal(self._app, title, result_rows, hdr_color=self._PRPDK)
        except Exception as e:
            _show_modal(self._app, "LINEAR ALGEBRA", [],
                        error=f"⚠  {e}", hdr_color=self._PRPDK)


# ── Fourier Series page ───────────────────────────────────────────────────────
class FourierPage(Page):
    _ORG   = "#F97316"
    _ORGDK = "#C05010"

    def __init__(self, app):
        super().__init__(app)
        self.cv = tk.Canvas(self, width=W, height=H,
                            bd=0, highlightthickness=0, bg=SKY)
        self.cv.place(x=0, y=0)
        self._draw()

    def _draw(self):
        cv = self.cv
        cv.create_rectangle(0, 0, W, H, fill=SKY, outline="")
        self._purplebar(cv)
        self._topbar(cv, "topics")
        otxt(cv, W//2, 148, "FOURIER SERIES",
             ("OPTIVagRound-Bold", 54), fill=WHITE, ol=NAVY, ow=4)

        cx = W // 2
        cw = 880
        x1, x2 = cx - cw//2, cx + cw//2

        rr(cv, x1, 190, x2, 420, r=30, fill=CARD, outline="")

        cv.create_text(x1+40, 222, anchor="w",
                       font=("OPTIVagRound-Bold", 15), fill=NAVY,
                       text="f(x) expression in Python syntax  (use x as variable):")
        self.expr = tk.Entry(self, font=("OPTIVagRound-Bold", 18),
                             bg="#D6EEFA", fg=NAVY, relief="flat",
                             highlightthickness=2, highlightbackground=NAVY,
                             insertbackground=NAVY, justify="center")
        self.expr.insert(0, "x")
        self.expr.place(x=x1+40, y=248, height=42, width=cw-80)

        cv.create_text(x1+40, 315, anchor="w",
                       font=("OPTIVagRound-Bold", 15), fill=NAVY,
                       text="Period  T  (default 2π):")
        self.period = tk.Entry(self, font=("OPTIVagRound-Bold", 18),
                               bg="#D6EEFA", fg=NAVY, relief="flat",
                               highlightthickness=2, highlightbackground=NAVY,
                               insertbackground=NAVY, justify="center", width=14)
        self.period.insert(0, "6.2832")
        self.period.place(x=x1+340, y=295, height=42)

        cv.create_text(x1+40, 375, anchor="w",
                       font=("OPTIVagRound-Bold", 15), fill=NAVY,
                       text="Number of harmonics  N:")
        self.nterms = tk.Entry(self, font=("OPTIVagRound-Bold", 18),
                               bg="#D6EEFA", fg=NAVY, relief="flat",
                               highlightthickness=2, highlightbackground=NAVY,
                               insertbackground=NAVY, justify="center", width=6)
        self.nterms.insert(0, "5")
        self.nterms.place(x=x1+340, y=355, height=42)

        cbtn(cv, cx-130, 435, cx+130, 488, "CALCULATE",
             ("OPTIVagRound-Bold", 20), self._ORG, self._ORGDK, self._calc, r=24)

    def _calc(self):
        import re as _re
        raw = self.expr.get().strip()
        if not raw:
            _show_modal(self._app, "FOURIER SERIES", [],
                        error="⚠  Enter an expression in x", hdr_color=self._ORGDK)
            return
        try:
            T  = float(self.period.get())
            N  = int(self.nterms.get())
            L  = T / 2
            x  = sp.Symbol("x")
            f  = sp.sympify(raw)
            a0 = float(sp.integrate(f, (x, -L, L)) / L)
            rows = [("a₀/2:", f"{a0/2:.6g}")]
            for n in range(1, N + 1):
                an = float(sp.integrate(f * sp.cos(n * sp.pi * x / L), (x, -L, L)) / L)
                bn = float(sp.integrate(f * sp.sin(n * sp.pi * x / L), (x, -L, L)) / L)
                rows.append((f"a{n}:", f"{an:.6g}"))
                rows.append((f"b{n}:", f"{bn:.6g}"))
            _show_modal(self._app, "FOURIER SERIES", rows, hdr_color=self._ORGDK)
        except Exception as e:
            _show_modal(self._app, "FOURIER SERIES", [],
                        error=f"⚠  {e}", hdr_color=self._ORGDK)


# ── Laplace Transform page ────────────────────────────────────────────────────
class LaplacePage(Page):
    _PINK   = "#EC4899"
    _PINKDK = "#A01060"

    def __init__(self, app):
        super().__init__(app)
        self.cv = tk.Canvas(self, width=W, height=H,
                            bd=0, highlightthickness=0, bg=SKY)
        self.cv.place(x=0, y=0)
        self._draw()

    def _draw(self):
        cv = self.cv
        cv.create_rectangle(0, 0, W, H, fill=SKY, outline="")
        self._purplebar(cv)
        self._topbar(cv, "topics")
        otxt(cv, W//2, 148, "LAPLACE TRANSFORM",
             ("OPTIVagRound-Bold", 48), fill=WHITE, ol=NAVY, ow=4)

        cx = W // 2
        cw = 880
        x1, x2 = cx - cw//2, cx + cw//2

        rr(cv, x1, 190, x2, 360, r=30, fill=CARD, outline="")

        ops = ["Laplace Transform", "Inverse Laplace"]
        self.op_var = tk.StringVar(value=ops[0])
        cb = ttk.Combobox(self, textvariable=self.op_var, values=ops,
                          font=("OPTIVagRound-Bold", 16), state="readonly", width=22)
        cb.place(x=x1+40, y=215, height=40)

        cv.create_text(x1+40, 280, anchor="w",
                       font=("OPTIVagRound-Bold", 15), fill=NAVY,
                       text="Expression  (use  t  for Laplace,  s  for Inverse):")
        self.expr = tk.Entry(self, font=("OPTIVagRound-Bold", 18),
                             bg="#D6EEFA", fg=NAVY, relief="flat",
                             highlightthickness=2, highlightbackground=NAVY,
                             insertbackground=NAVY, justify="center")
        self.expr.insert(0, "exp(-t)")
        self.expr.place(x=x1+40, y=305, height=42, width=cw-80)
        self.expr.bind("<Return>", lambda e: self._calc())

        cbtn(cv, cx-130, 375, cx+130, 428, "CALCULATE",
             ("OPTIVagRound-Bold", 20), self._PINK, self._PINKDK, self._calc, r=24)

    def _calc(self):
        raw = self.expr.get().strip()
        if not raw:
            _show_modal(self._app, "LAPLACE", [],
                        error="⚠  Enter an expression", hdr_color=self._PINKDK)
            return
        try:
            t, s = sp.Symbol("t", positive=True), sp.Symbol("s")
            op   = self.op_var.get()
            expr = sp.sympify(raw)
            if op == "Laplace Transform":
                result = sp.laplace_transform(expr, t, s, noconds=True)
                rows = [
                    ("f(t):",  sp.pretty(expr,  use_unicode=True)),
                    ("F(s):",  sp.pretty(result, use_unicode=True)),
                    ("F(s) simplified:", str(sp.simplify(result))),
                ]
            else:
                result = sp.inverse_laplace_transform(expr, s, t, noconds=True)
                rows = [
                    ("F(s):",  sp.pretty(expr,   use_unicode=True)),
                    ("f(t):",  sp.pretty(result,  use_unicode=True)),
                    ("f(t) simplified:", str(sp.simplify(result))),
                ]
            _show_modal(self._app, op.upper(), rows, hdr_color=self._PINKDK)
        except Exception as e:
            _show_modal(self._app, "LAPLACE", [],
                        error=f"⚠  {e}", hdr_color=self._PINKDK)


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    App().mainloop()
