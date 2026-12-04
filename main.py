# ============================================================
#  SMART EXAM PREPARATION TRACKER — GUI VERSION
#  Student: Bonto, Tristan James | SR-Code: 25-01894
#  Course: CC 102 - Advanced Computer Programming
#  Section: CS 1106 | BatStateU Alangilan
#  UI: Python Tkinter (built-in, no install needed)
# ============================================================

import json
import os
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# ─── COLORS & FONTS ─────────────────────────────────────────
BG        = "#0d0f14"
SURFACE   = "#161921"
SURFACE2  = "#1e222d"
BORDER    = "#2a2f3e"
ACCENT    = "#7ee8a2"
ACCENT2   = "#f7c948"
DANGER    = "#ff6b6b"
MUTED     = "#5a6070"
TEXT      = "#e8eaf0"
TEXT2     = "#a0a8bc"

FONT_H1   = ("Segoe UI", 18, "bold")
FONT_H2   = ("Segoe UI", 13, "bold")
FONT_BODY = ("Courier New", 11)
FONT_SM   = ("Courier New", 10)
FONT_BTN  = ("Segoe UI", 10, "bold")

DATA_FILE = "exam_prep_data.json"

# ─── DATA STORE ─────────────────────────────────────────────
study_data = {}


def load_data():
    global study_data
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            study_data = json.load(f)


def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(study_data, f, indent=2)


# ─── HELPER FUNCTIONS ────────────────────────────────────────
def avg_confidence(confidences):
    if not confidences:
        return 0
    return sum(confidences) / len(confidences)


def get_status(avg, reviews):
    if avg == 0 or reviews == 0:
        return "⚠ Weak"
    if avg < 3 or reviews < 2:
        return "~ Improving"
    return "✓ Strong"


def categorize_topics():
    weak, ok, strong = [], [], []
    for subj, topics in study_data.items():
        for topic, info in topics.items():
            avg = avg_confidence(info["confidences"])
            reviews = len(info["reviews"])
            status = get_status(avg, reviews)
            entry = (subj, topic, avg, reviews)
            if "Weak" in status:
                weak.append(entry)
            elif "Improving" in status:
                ok.append(entry)
            else:
                strong.append(entry)
    weak.sort(key=lambda x: x[2])
    return weak, ok, strong


# ─── STYLED WIDGETS ──────────────────────────────────────────
def styled_frame(parent, bg=SURFACE, padx=0, pady=0, **kw):
    f = tk.Frame(parent, bg=bg, padx=padx, pady=pady, **kw)
    return f


def styled_label(parent, text, font=FONT_BODY, fg=TEXT, bg=SURFACE, anchor="w", **kw):
    return tk.Label(parent, text=text, font=font, fg=fg, bg=bg, anchor=anchor, **kw)


def styled_button(parent, text, command, color=ACCENT, fg=BG, width=18):
    return tk.Button(
        parent, text=text, command=command,
        bg=color, fg=fg, font=FONT_BTN,
        relief="flat", cursor="hand2",
        activebackground=ACCENT2, activeforeground=BG,
        padx=10, pady=6, width=width, bd=0
    )


def styled_entry(parent, textvariable=None, width=28):
    e = tk.Entry(
        parent, textvariable=textvariable,
        bg=SURFACE2, fg=TEXT, insertbackground=ACCENT,
        font=FONT_BODY, relief="flat",
        highlightthickness=1, highlightcolor=ACCENT,
        highlightbackground=BORDER, width=width
    )
    return e


def styled_combo(parent, values, textvariable=None, width=26):
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Dark.TCombobox",
        fieldbackground=SURFACE2, background=SURFACE2,
        foreground=TEXT, selectbackground=ACCENT,
        selectforeground=BG, arrowcolor=ACCENT,
        bordercolor=BORDER, lightcolor=BORDER, darkcolor=BORDER
    )
    c = ttk.Combobox(
        parent, values=values, textvariable=textvariable,
        width=width, style="Dark.TCombobox",
        font=FONT_BODY, state="readonly"
    )
    return c


def section_label(parent, text, bg=SURFACE):
    f = tk.Frame(parent, bg=ACCENT, height=2)
    f.pack(fill="x", pady=(16, 4))
    tk.Label(parent, text=text.upper(), font=("Segoe UI", 9, "bold"),
             fg=ACCENT, bg=bg, anchor="w").pack(fill="x", padx=4)


# ─── MAIN APP ────────────────────────────────────────────────
class ExamTrackerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Smart Exam Preparation Tracker")
        self.geometry("920x640")
        self.configure(bg=BG)
        self.resizable(True, True)
        load_data()
        self._build_ui()

    def _build_ui(self):
        # ── Header ──
        header = tk.Frame(self, bg=SURFACE, pady=12)
        header.pack(fill="x")
        tk.Label(header, text="SMART EXAM PREPARATION TRACKER",
                 font=("Segoe UI", 16, "bold"), fg=ACCENT, bg=SURFACE).pack()
        tk.Label(header, text="Know what you know, fix what you don't.",
                 font=FONT_SM, fg=MUTED, bg=SURFACE).pack()

        # ── Notebook Tabs ──
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Dark.TNotebook", background=BG, borderwidth=0)
        style.configure("Dark.TNotebook.Tab",
            background=SURFACE2, foreground=TEXT2,
            padding=[14, 6], font=FONT_BTN, borderwidth=0
        )
        style.map("Dark.TNotebook.Tab",
            background=[("selected", ACCENT)],
            foreground=[("selected", BG)]
        )

        nb = ttk.Notebook(self, style="Dark.TNotebook")
        nb.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_dashboard = styled_frame(nb, bg=BG)
        self.tab_subjects  = styled_frame(nb, bg=BG)
        self.tab_log       = styled_frame(nb, bg=BG)
        self.tab_analysis  = styled_frame(nb, bg=BG)

        nb.add(self.tab_dashboard, text="📊  Dashboard")
        nb.add(self.tab_subjects,  text="📚  Subjects")
        nb.add(self.tab_log,       text="✏️  Log Review")
        nb.add(self.tab_analysis,  text="🔍  Analysis")

        nb.bind("<<NotebookTabChanged>>", self._on_tab_change)

        self._build_dashboard()
        self._build_subjects()
        self._build_log()
        self._build_analysis()

    def _on_tab_change(self, event):
        tab = event.widget.index("current")
        if tab == 0:
            self._refresh_dashboard()
        elif tab == 1:
            self._refresh_subjects_list()
        elif tab == 2:
            self._refresh_log_dropdowns()
        elif tab == 3:
            self._refresh_analysis()

    # ── DASHBOARD ────────────────────────────────────────────
    def _build_dashboard(self):
        p = self.tab_dashboard
        pad = dict(padx=16, pady=6)

        tk.Label(p, text="Overview", font=FONT_H1, fg=TEXT, bg=BG).pack(anchor="w", **pad)

        # Stat boxes
        self.stat_frame = tk.Frame(p, bg=BG)
        self.stat_frame.pack(fill="x", padx=16, pady=4)

        self.stat_labels = {}
        for col, (key, label, color) in enumerate([
            ("subjects", "Subjects",       ACCENT),
            ("topics",   "Topics",         ACCENT),
            ("reviews",  "Review Sessions",ACCENT2),
            ("weak",     "Weak Topics",    DANGER),
            ("strong",   "Strong Topics",  ACCENT),
        ]):
            box = tk.Frame(self.stat_frame, bg=SURFACE, padx=14, pady=10,
                           highlightthickness=1, highlightbackground=BORDER)
            box.grid(row=0, column=col, padx=4, sticky="nsew")
            self.stat_frame.columnconfigure(col, weight=1)
            val_lbl = tk.Label(box, text="0", font=("Segoe UI", 26, "bold"), fg=color, bg=SURFACE)
            val_lbl.pack()
            tk.Label(box, text=label, font=FONT_SM, fg=MUTED, bg=SURFACE).pack()
            self.stat_labels[key] = val_lbl

        # Recent activity
        tk.Label(p, text="Recent Activity", font=FONT_H2, fg=TEXT2, bg=BG).pack(anchor="w", padx=16, pady=(12,2))
        frame = tk.Frame(p, bg=SURFACE, padx=12, pady=8,
                         highlightthickness=1, highlightbackground=BORDER)
        frame.pack(fill="both", expand=True, padx=16, pady=4)

        cols = ("Topic", "Subject", "Date", "Confidence")
        self.dash_tree = ttk.Treeview(frame, columns=cols, show="headings", height=8)
        self._style_treeview(self.dash_tree, cols)
        self.dash_tree.column("Topic",      width=220)
        self.dash_tree.column("Subject",    width=160)
        self.dash_tree.column("Date",       width=160)
        self.dash_tree.column("Confidence", width=110)

        sb = ttk.Scrollbar(frame, orient="vertical", command=self.dash_tree.yview)
        self.dash_tree.configure(yscrollcommand=sb.set)
        self.dash_tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        self._refresh_dashboard()

    def _refresh_dashboard(self):
        total_topics = 0
        total_reviews = 0
        weak_c = strong_c = 0

        events = []
        for subj, topics in study_data.items():
            for topic, info in topics.items():
                total_topics += 1
                reviews = len(info["reviews"])
                total_reviews += reviews
                avg = avg_confidence(info["confidences"])
                status = get_status(avg, reviews)
                if "Weak" in status: weak_c += 1
                if "Strong" in status: strong_c += 1
                for i, r in enumerate(info["reviews"]):
                    conf = info["confidences"][i] if i < len(info["confidences"]) else 0
                    events.append((subj, topic, r, conf))

        self.stat_labels["subjects"].config(text=str(len(study_data)))
        self.stat_labels["topics"].config(text=str(total_topics))
        self.stat_labels["reviews"].config(text=str(total_reviews))
        self.stat_labels["weak"].config(text=str(weak_c))
        self.stat_labels["strong"].config(text=str(strong_c))

        events.sort(key=lambda x: x[2], reverse=True)
        self.dash_tree.delete(*self.dash_tree.get_children())
        for subj, topic, date, conf in events[:12]:
            stars = "★" * conf + "☆" * (5 - conf)
            dt = datetime.fromisoformat(date).strftime("%b %d, %Y %I:%M %p")
            self.dash_tree.insert("", "end", values=(topic, subj, dt, stars))

    # ── SUBJECTS ─────────────────────────────────────────────
    def _build_subjects(self):
        p = self.tab_subjects
        tk.Label(p, text="Manage Subjects & Topics", font=FONT_H1, fg=TEXT, bg=BG).pack(anchor="w", padx=16, pady=6)

        # Add form
        form = tk.Frame(p, bg=SURFACE, padx=16, pady=12,
                        highlightthickness=1, highlightbackground=BORDER)
        form.pack(fill="x", padx=16, pady=4)

        row = tk.Frame(form, bg=SURFACE)
        row.pack(fill="x")

        tk.Label(row, text="Subject:", font=FONT_BODY, fg=TEXT2, bg=SURFACE).grid(row=0, column=0, sticky="w", padx=(0,8))
        self.subj_var = tk.StringVar()
        styled_entry(row, textvariable=self.subj_var, width=22).grid(row=0, column=1, padx=4)

        tk.Label(row, text="Topic:", font=FONT_BODY, fg=TEXT2, bg=SURFACE).grid(row=0, column=2, sticky="w", padx=(12,8))
        self.topic_var = tk.StringVar()
        styled_entry(row, textvariable=self.topic_var, width=22).grid(row=0, column=3, padx=4)

        styled_button(row, "+ Add", self._add_subject_topic, width=10).grid(row=0, column=4, padx=(12,0))

        # Subject list tree
        tk.Label(p, text="Your Subjects & Topics", font=FONT_H2, fg=TEXT2, bg=BG).pack(anchor="w", padx=16, pady=(10,2))

        frame = tk.Frame(p, bg=SURFACE, padx=10, pady=8,
                         highlightthickness=1, highlightbackground=BORDER)
        frame.pack(fill="both", expand=True, padx=16, pady=4)

        cols = ("Subject", "Topic", "Sessions", "Avg Confidence", "Status")
        self.subj_tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        self._style_treeview(self.subj_tree, cols)
        self.subj_tree.column("Subject",        width=160)
        self.subj_tree.column("Topic",          width=200)
        self.subj_tree.column("Sessions",       width=80)
        self.subj_tree.column("Avg Confidence", width=130)
        self.subj_tree.column("Status",         width=120)

        sb = ttk.Scrollbar(frame, orient="vertical", command=self.subj_tree.yview)
        self.subj_tree.configure(yscrollcommand=sb.set)
        self.subj_tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        styled_button(p, "🗑 Delete Selected", self._delete_selected,
                      color=DANGER, fg=TEXT, width=20).pack(pady=6)

        self._refresh_subjects_list()

    def _add_subject_topic(self):
        subj  = self.subj_var.get().strip()
        topic = self.topic_var.get().strip()
        if not subj:
            messagebox.showwarning("Missing Input", "Please enter a subject name.")
            return
        if subj not in study_data:
            study_data[subj] = {}
        if topic:
            if topic in study_data[subj]:
                messagebox.showinfo("Exists", f"Topic '{topic}' already exists in '{subj}'.")
                return
            study_data[subj][topic] = {"reviews": [], "confidences": []}
            messagebox.showinfo("Added", f"✓ '{topic}' added under '{subj}'.")
        else:
            messagebox.showinfo("Added", f"✓ Subject '{subj}' added.")
        save_data()
        self.subj_var.set("")
        self.topic_var.set("")
        self._refresh_subjects_list()

    def _delete_selected(self):
        sel = self.subj_tree.selection()
        if not sel:
            messagebox.showwarning("No Selection", "Select a row to delete.")
            return
        item = self.subj_tree.item(sel[0])["values"]
        subj, topic = str(item[0]), str(item[1])
        if not messagebox.askyesno("Confirm", f"Delete '{topic}' from '{subj}'?"):
            return
        if subj in study_data and topic in study_data[subj]:
            del study_data[subj][topic]
            if not study_data[subj]:
                del study_data[subj]
        save_data()
        self._refresh_subjects_list()

    def _refresh_subjects_list(self):
        self.subj_tree.delete(*self.subj_tree.get_children())
        for subj, topics in study_data.items():
            for topic, info in topics.items():
                avg = avg_confidence(info["confidences"])
                reviews = len(info["reviews"])
                status = get_status(avg, reviews)
                avg_str = f"{avg:.1f} / 5" if avg > 0 else "Unrated"
                self.subj_tree.insert("", "end", values=(subj, topic, reviews, avg_str, status))

    # ── LOG REVIEW ───────────────────────────────────────────
    def _build_log(self):
        p = self.tab_log
        tk.Label(p, text="Log a Review Session", font=FONT_H1, fg=TEXT, bg=BG).pack(anchor="w", padx=16, pady=6)

        form = tk.Frame(p, bg=SURFACE, padx=20, pady=16,
                        highlightthickness=1, highlightbackground=BORDER)
        form.pack(fill="x", padx=16, pady=4)

        # Subject dropdown
        tk.Label(form, text="Subject", font=FONT_BODY, fg=TEXT2, bg=SURFACE).grid(row=0, column=0, sticky="w", pady=4)
        self.log_subj_var = tk.StringVar()
        self.log_subj_combo = styled_combo(form, [], textvariable=self.log_subj_var)
        self.log_subj_combo.grid(row=0, column=1, sticky="w", padx=12, pady=4)
        self.log_subj_combo.bind("<<ComboboxSelected>>", self._update_topic_combo)

        # Topic dropdown
        tk.Label(form, text="Topic", font=FONT_BODY, fg=TEXT2, bg=SURFACE).grid(row=1, column=0, sticky="w", pady=4)
        self.log_topic_var = tk.StringVar()
        self.log_topic_combo = styled_combo(form, [], textvariable=self.log_topic_var)
        self.log_topic_combo.grid(row=1, column=1, sticky="w", padx=12, pady=4)

        # Confidence rating (star buttons)
        tk.Label(form, text="Confidence (1–5 ★)", font=FONT_BODY, fg=TEXT2, bg=SURFACE).grid(row=2, column=0, sticky="w", pady=8)
        star_frame = tk.Frame(form, bg=SURFACE)
        star_frame.grid(row=2, column=1, sticky="w", padx=12)

        self.star_rating = tk.IntVar(value=0)
        self.star_buttons = []
        for i in range(1, 6):
            btn = tk.Button(
                star_frame, text="☆", font=("Segoe UI", 20),
                fg=MUTED, bg=SURFACE, relief="flat", cursor="hand2",
                activebackground=SURFACE, bd=0,
                command=lambda v=i: self._set_stars(v)
            )
            btn.pack(side="left", padx=2)
            self.star_buttons.append(btn)

        tk.Label(form, text="1=Very Low  3=Moderate  5=Very High",
                 font=FONT_SM, fg=MUTED, bg=SURFACE).grid(row=3, column=1, sticky="w", padx=12)

        styled_button(form, "✓ Log Session", self._log_review, width=16).grid(
            row=4, column=0, columnspan=2, pady=(14, 0), sticky="w")

        # Today's log
        tk.Label(p, text="Today's Sessions", font=FONT_H2, fg=TEXT2, bg=BG).pack(anchor="w", padx=16, pady=(12,2))
        frame = tk.Frame(p, bg=SURFACE, padx=10, pady=8,
                         highlightthickness=1, highlightbackground=BORDER)
        frame.pack(fill="both", expand=True, padx=16, pady=4)

        cols = ("Topic", "Subject", "Time", "Confidence")
        self.log_tree = ttk.Treeview(frame, columns=cols, show="headings", height=8)
        self._style_treeview(self.log_tree, cols)
        self.log_tree.column("Topic",       width=200)
        self.log_tree.column("Subject",     width=160)
        self.log_tree.column("Time",        width=140)
        self.log_tree.column("Confidence",  width=110)

        sb = ttk.Scrollbar(frame, orient="vertical", command=self.log_tree.yview)
        self.log_tree.configure(yscrollcommand=sb.set)
        self.log_tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        self._refresh_log_dropdowns()

    def _set_stars(self, val):
        self.star_rating.set(val)
        for i, btn in enumerate(self.star_buttons):
            btn.config(text="★" if i < val else "☆",
                       fg=ACCENT2 if i < val else MUTED)

    def _update_topic_combo(self, event=None):
        subj = self.log_subj_var.get()
        topics = list(study_data.get(subj, {}).keys())
        self.log_topic_combo["values"] = topics
        self.log_topic_var.set(topics[0] if topics else "")

    def _log_review(self):
        subj  = self.log_subj_var.get()
        topic = self.log_topic_var.get()
        conf  = self.star_rating.get()

        if not subj or not topic:
            messagebox.showwarning("Missing", "Please select a subject and topic.")
            return
        if conf == 0:
            messagebox.showwarning("Missing", "Please rate your confidence (1–5 stars).")
            return

        now = datetime.now().isoformat()
        study_data[subj][topic]["reviews"].append(now)
        study_data[subj][topic]["confidences"].append(conf)
        save_data()

        stars = "★" * conf + "☆" * (5 - conf)
        messagebox.showinfo("Logged!", f"✓ Review logged for '{topic}'\nConfidence: {stars}")

        self._set_stars(0)
        self._refresh_log_today()
        self._refresh_dashboard()

    def _refresh_log_dropdowns(self):
        subjects = list(study_data.keys())
        self.log_subj_combo["values"] = subjects
        if subjects:
            self.log_subj_var.set(subjects[0])
            self._update_topic_combo()
        self._refresh_log_today()

    def _refresh_log_today(self):
        today = datetime.now().date()
        self.log_tree.delete(*self.log_tree.get_children())
        for subj, topics in study_data.items():
            for topic, info in topics.items():
                for i, r in enumerate(info["reviews"]):
                    dt = datetime.fromisoformat(r)
                    if dt.date() == today:
                        conf = info["confidences"][i] if i < len(info["confidences"]) else 0
                        stars = "★" * conf + "☆" * (5 - conf)
                        self.log_tree.insert("", "end", values=(
                            topic, subj, dt.strftime("%I:%M %p"), stars
                        ))

    # ── ANALYSIS ─────────────────────────────────────────────
    def _build_analysis(self):
        p = self.tab_analysis
        tk.Label(p, text="Weak Topic Analysis", font=FONT_H1, fg=TEXT, bg=BG).pack(anchor="w", padx=16, pady=6)

        # Stat row
        self.anal_stat_frame = tk.Frame(p, bg=BG)
        self.anal_stat_frame.pack(fill="x", padx=16, pady=4)
        self.anal_stats = {}
        for col, (key, label, color) in enumerate([
            ("weak",     "⚠ Weak",      DANGER),
            ("ok",       "~ Improving", ACCENT2),
            ("strong",   "✓ Strong",    ACCENT),
        ]):
            box = tk.Frame(self.anal_stat_frame, bg=SURFACE, padx=20, pady=10,
                           highlightthickness=1, highlightbackground=BORDER)
            box.grid(row=0, column=col, padx=6, sticky="nsew")
            self.anal_stat_frame.columnconfigure(col, weight=1)
            val_lbl = tk.Label(box, text="0", font=("Segoe UI", 28, "bold"), fg=color, bg=SURFACE)
            val_lbl.pack()
            tk.Label(box, text=label, font=FONT_SM, fg=MUTED, bg=SURFACE).pack()
            self.anal_stats[key] = val_lbl

        # Analysis tree
        tk.Label(p, text="All Topics by Priority", font=FONT_H2, fg=TEXT2, bg=BG).pack(anchor="w", padx=16, pady=(10,2))
        frame = tk.Frame(p, bg=SURFACE, padx=10, pady=8,
                         highlightthickness=1, highlightbackground=BORDER)
        frame.pack(fill="both", expand=True, padx=16, pady=4)

        cols = ("Status", "Topic", "Subject", "Sessions", "Avg Confidence")
        self.anal_tree = ttk.Treeview(frame, columns=cols, show="headings", height=10)
        self._style_treeview(self.anal_tree, cols)
        self.anal_tree.column("Status",         width=110)
        self.anal_tree.column("Topic",          width=200)
        self.anal_tree.column("Subject",        width=160)
        self.anal_tree.column("Sessions",       width=80)
        self.anal_tree.column("Avg Confidence", width=130)

        sb = ttk.Scrollbar(frame, orient="vertical", command=self.anal_tree.yview)
        self.anal_tree.configure(yscrollcommand=sb.set)
        self.anal_tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        styled_button(p, "📄 Generate & Save Report",
                      self._generate_report, width=24).pack(pady=6)

        self._refresh_analysis()

    def _refresh_analysis(self):
        weak, ok, strong = categorize_topics()

        self.anal_stats["weak"].config(text=str(len(weak)))
        self.anal_stats["ok"].config(text=str(len(ok)))
        self.anal_stats["strong"].config(text=str(len(strong)))

        self.anal_tree.delete(*self.anal_tree.get_children())
        for subj, topic, avg, reviews in weak:
            self.anal_tree.insert("", "end", values=(
                "⚠ Weak", topic, subj, reviews,
                f"{avg:.1f} / 5" if avg > 0 else "Unrated"
            ), tags=("weak",))
        for subj, topic, avg, reviews in ok:
            self.anal_tree.insert("", "end", values=(
                "~ Improving", topic, subj, reviews, f"{avg:.1f} / 5"
            ), tags=("ok",))
        for subj, topic, avg, reviews in strong:
            self.anal_tree.insert("", "end", values=(
                "✓ Strong", topic, subj, reviews, f"{avg:.1f} / 5"
            ), tags=("strong",))

        self.anal_tree.tag_configure("weak",   foreground=DANGER)
        self.anal_tree.tag_configure("ok",     foreground=ACCENT2)
        self.anal_tree.tag_configure("strong", foreground=ACCENT)

    def _generate_report(self):
        weak, ok, strong = categorize_topics()
        total_topics  = sum(len(t) for t in study_data.values())
        total_reviews = sum(
            len(info["reviews"])
            for topics in study_data.values()
            for info in topics.values()
        )

        filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, "w") as f:
            f.write("=" * 55 + "\n")
            f.write("  SMART EXAM PREPARATION TRACKER — REPORT\n")
            f.write(f"  {datetime.now().strftime('%B %d, %Y  %I:%M %p')}\n")
            f.write("=" * 55 + "\n\n")
            f.write(f"  Subjects : {len(study_data)}\n")
            f.write(f"  Topics   : {total_topics}\n")
            f.write(f"  Reviews  : {total_reviews}\n\n")
            f.write(f"  Weak     : {len(weak)}\n")
            f.write(f"  Improving: {len(ok)}\n")
            f.write(f"  Strong   : {len(strong)}\n\n")
            f.write("─" * 55 + "\n")
            f.write("  ⚠ WEAK TOPICS:\n")
            for subj, topic, avg, reviews in weak:
                f.write(f"    - [{subj}] {topic} | Reviews: {reviews} | Avg: {avg:.1f}/5\n")
            f.write("\n  ~ IMPROVING:\n")
            for subj, topic, avg, reviews in ok:
                f.write(f"    - [{subj}] {topic} | Reviews: {reviews} | Avg: {avg:.1f}/5\n")
            f.write("\n  ✓ STRONG:\n")
            for subj, topic, avg, reviews in strong:
                f.write(f"    - [{subj}] {topic} | Reviews: {reviews} | Avg: {avg:.1f}/5\n")

        messagebox.showinfo("Report Saved", f"✓ Report saved as:\n{filename}")

    # ── TREEVIEW STYLE ───────────────────────────────────────
    def _style_treeview(self, tree, cols):
        style = ttk.Style()
        style.configure("Treeview",
            background=SURFACE2, foreground=TEXT,
            fieldbackground=SURFACE2, rowheight=28,
            font=FONT_SM, borderwidth=0
        )
        style.configure("Treeview.Heading",
            background=SURFACE, foreground=ACCENT,
            font=("Segoe UI", 10, "bold"), relief="flat"
        )
        style.map("Treeview", background=[("selected", ACCENT)],
                  foreground=[("selected", BG)])
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, anchor="w")


# ─── ENTRY POINT ────────────────────────────────────────────
if __name__ == "__main__":
    app = ExamTrackerApp()
    app.mainloop()