import sqlite3
import random
import tkinter as tk
from tkinter import ttk, messagebox

# ── Datenbank ──────────────────────────────────────────────────────────────
conn = sqlite3.connect("vokabeltrainer.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS vokabeltrainer (
    deutsch TEXT,
    englisch TEXT
)
""")
conn.commit()

woerterbuch = {"apfel": "apple"}
cursor.execute("SELECT deutsch, englisch FROM vokabeltrainer")
for deutsch, englisch in cursor.fetchall():
    woerterbuch[deutsch.lower()] = englisch.lower()

zaehler = 0
woerter = 0
benutzername = ""

# ── Fenster ────────────────────────────────────────────────────────────────
fenster = tk.Tk()
fenster.title("Vokabel Trainer")
fenster.geometry("520x480")
fenster.minsize(400, 380)

# ── Farben & Schriften ─────────────────────────────────────────────────────
BG        = "#eef1f7"
CARD      = "#ffffff"
BORDER    = "#c8cfe0"
ACCENT    = "#4a6fa5"
BTN_PRI   = "#4a6fa5"
BTN_PRI_H = "#3a5a8f"
BTN_SEC   = "#d0d8ea"
BTN_SEC_H = "#b8c4db"
BTN_WARN  = "#c0392b"
BTN_WARN_H= "#a93226"
TXT       = "#1e2433"
TXT_SUB   = "#5a6480"
SUCCESS   = "#2e7d32"
ERROR     = "#c62828"
WARN      = "#e65100"

FONT_TITLE = ("Segoe UI", 14, "bold")
FONT_HEAD  = ("Segoe UI", 11, "bold")
FONT_BODY  = ("Segoe UI", 10)
FONT_SMALL = ("Segoe UI", 9)
FONT_MONO  = ("Consolas", 10)

fenster.configure(bg=BG)

# ── Warnmeldung beim Schließen ─────────────────────────────────────────────
def beim_schliessen():
    if messagebox.askokcancel(
        "Programm beenden",
        "Möchtest du den Vokabeltrainer wirklich schließen?"
    ):
        conn.close()
        fenster.destroy()

fenster.protocol("WM_DELETE_WINDOW", beim_schliessen)

# ── Hilfsfunktionen ────────────────────────────────────────────────────────
def clear():
    for w in fenster.winfo_children():
        w.destroy()

def lbl(parent, text, font=FONT_BODY, fg=TXT, bg=None, **kw):
    return tk.Label(parent, text=text, font=font, fg=fg,
                    bg=bg if bg is not None else parent["bg"], **kw)

def btn(parent, text, command, primary=True, width=18, danger=False):
    if danger:
        bg, hov, fg = BTN_WARN, BTN_WARN_H, "#ffffff"
    elif primary:
        bg, hov, fg = BTN_PRI, BTN_PRI_H, "#ffffff"
    else:
        bg, hov, fg = BTN_SEC, BTN_SEC_H, TXT
    b = tk.Button(parent, text=text, command=command,
                  font=FONT_BODY, fg=fg, bg=bg,
                  activebackground=hov, activeforeground=fg,
                  relief="flat", bd=0, cursor="hand2",
                  width=width, pady=5, padx=8)
    b.bind("<Enter>", lambda e: b.config(bg=hov))
    b.bind("<Leave>", lambda e: b.config(bg=bg))
    return b

def entry(parent, width=26):
    e = tk.Entry(parent, font=FONT_BODY, bg=CARD, fg=TXT,
                 insertbackground=TXT, relief="solid", bd=1,
                 highlightthickness=1, highlightbackground=BORDER,
                 highlightcolor=ACCENT, width=width)
    return e

def card_frame(parent, **kw):
    outer = tk.Frame(parent, bg=BORDER)
    inner = tk.Frame(outer, bg=CARD, **kw)
    inner.pack(padx=1, pady=1, fill="both", expand=True)
    return outer, inner

def trennlinie(parent):
    tk.Frame(parent, bg=BORDER, height=1).pack(fill="x", padx=20, pady=4)

def page_header(title):
    tk.Frame(fenster, bg=ACCENT, height=3).pack(fill="x")
    lbl(fenster, title, font=FONT_TITLE, fg=ACCENT, bg=BG).pack(pady=(14, 2))
    trennlinie(fenster)

# ══════════════════════════════════════════════════════════════════════════
def start():

    def menu():

        # ── Vokabel hinzufügen ─────────────────────────────────────────
        def vokabel_hinzufuegen():
            clear()
            page_header("➕  Neue Vokabel hinzufügen")

            outer, card = card_frame(fenster, padx=30, pady=20)
            outer.pack(padx=30, fill="x")

            lbl(card, "Deutsch:", bg=CARD).pack(anchor="w")
            de_e = entry(card)
            de_e.pack(anchor="w", pady=(2, 10), fill="x")

            lbl(card, "Englisch:", bg=CARD).pack(anchor="w")
            en_e = entry(card)
            en_e.pack(anchor="w", pady=(2, 4), fill="x")

            meldung = lbl(fenster, "", fg=TXT_SUB, bg=BG)
            meldung.pack(pady=6)

            def speichern():
                s = de_e.get().strip().lower()
                w = en_e.get().strip().lower()
                if not s:
                    meldung.config(text="⚠  Bitte ein deutsches Wort eingeben.", fg=WARN); return
                if any(c.isdigit() for c in s):
                    meldung.config(text="⚠  Zahlen sind nicht erlaubt.", fg=WARN); return
                if not w:
                    meldung.config(text="⚠  Bitte ein englisches Wort eingeben.", fg=WARN); return
                if any(c.isdigit() for c in w):
                    meldung.config(text="⚠  Zahlen sind nicht erlaubt.", fg=WARN); return
                if s in woerterbuch and woerterbuch[s] == w:
                    meldung.config(text="⚠  Diese Vokabel existiert bereits.", fg=WARN); return
                woerterbuch[s] = w
                cursor.execute("INSERT INTO vokabeltrainer (deutsch, englisch) VALUES (?, ?)", (s, w))
                conn.commit()
                meldung.config(text="✅  Vokabel erfolgreich gespeichert.", fg=SUCCESS)
                de_e.delete(0, tk.END)
                en_e.delete(0, tk.END)
                de_e.focus_set()

            en_e.bind("<Return>", lambda e: speichern())

            bf = tk.Frame(fenster, bg=BG)
            bf.pack(pady=4)
            btn(bf, "💾  Speichern", speichern, primary=True).pack(side="left", padx=6)
            btn(bf, "← Zurück", menu, primary=False).pack(side="left", padx=6)

            de_e.focus_set()

        # ── Vokabel trainieren ─────────────────────────────────────────
        def vokabel_trainieren():
            clear()
            page_header("🎯  Vokabeltraining")

            # Richtungsauswahl
            richtung_var = tk.StringVar(value="de_en")

            outer_r, card_r = card_frame(fenster, padx=20, pady=10)
            outer_r.pack(padx=30, fill="x")

            lbl(card_r, "Trainingsrichtung:", font=FONT_SMALL, fg=TXT_SUB, bg=CARD).pack(anchor="w")
            rb_frame = tk.Frame(card_r, bg=CARD)
            rb_frame.pack(anchor="w", pady=(4, 0))

            tk.Radiobutton(rb_frame, text="Deutsch  →  Englisch",
                           variable=richtung_var, value="de_en",
                           font=FONT_BODY, bg=CARD, fg=TXT,
                           activebackground=CARD, selectcolor=CARD).pack(side="left", padx=(0, 20))
            tk.Radiobutton(rb_frame, text="Englisch  →  Deutsch",
                           variable=richtung_var, value="en_de",
                           font=FONT_BODY, bg=CARD, fg=TXT,
                           activebackground=CARD, selectcolor=CARD).pack(side="left")

            train_wb = woerterbuch.copy()
            aktuelles = {"wort": ""}

            outer, card = card_frame(fenster, padx=30, pady=16)
            outer.pack(padx=30, fill="x", pady=(8, 0))

            frage = lbl(card, "Klicke auf 'Nächstes Wort' zum Starten",
                        font=FONT_HEAD, fg=ACCENT, bg=CARD)
            frage.pack(pady=(0, 12))

            an_e = entry(card, width=30)
            an_e.pack(pady=(0, 4), fill="x")

            fortschritt = lbl(card, "", font=FONT_SMALL, fg=TXT_SUB, bg=CARD)
            fortschritt.pack(anchor="e")

            meldung = lbl(fenster, "", fg=TXT_SUB, bg=BG)
            meldung.pack(pady=6)

            gesamt = [len(train_wb)]

            def neues_wort():
                if not train_wb:
                    frage.config(text="🎉  Alle Vokabeln richtig beantwortet!", fg=SUCCESS)
                    fortschritt.config(text="")
                    p_btn.config(state="disabled")
                    n_btn.config(state="disabled")
                    return
                w = random.choice(list(train_wb.keys()))
                aktuelles["wort"] = w
                erledigt = gesamt[0] - len(train_wb)
                fortschritt.config(text=f"{erledigt} / {gesamt[0]} erledigt")
                if richtung_var.get() == "de_en":
                    frage.config(text=f"Übersetze  {w}  ins Englische:", fg=ACCENT)
                else:
                    frage.config(text=f"Übersetze  {woerterbuch[w]}  ins Deutsche:", fg=ACCENT)
                an_e.delete(0, tk.END)
                meldung.config(text="")
                an_e.focus_set()

            def pruefen():
                global zaehler, woerter
                antwort = an_e.get().strip().lower()
                if not antwort:
                    meldung.config(text="⚠  Bitte eine Antwort eingeben.", fg=WARN); return
                w = aktuelles["wort"]
                if not w: return
                if richtung_var.get() == "de_en":
                    korrekt = woerterbuch[w].lower()
                else:
                    korrekt = w.lower()
                if antwort == korrekt:
                    meldung.config(text="✅  Richtig!", fg=SUCCESS)
                    zaehler += 1
                    train_wb.pop(w, None)
                else:
                    meldung.config(text=f"❌  Falsch!  Richtige Lösung: {korrekt}", fg=ERROR)
                woerter += 1

            an_e.bind("<Return>", lambda e: pruefen())

            bf = tk.Frame(fenster, bg=BG)
            bf.pack(pady=4)
            p_btn = btn(bf, "✔  Überprüfen",    pruefen,    primary=True)
            n_btn = btn(bf, "▶  Nächstes Wort",  neues_wort, primary=False)
            p_btn.pack(side="left", padx=5)
            n_btn.pack(side="left", padx=5)

            btn(fenster, "← Zurück zum Menü", menu, primary=False, width=22).pack(pady=6)

        # ── Wörterbuch anzeigen ────────────────────────────────────────
        def woerterbuch_anzeigen():
            clear()
            page_header("📖  Wörterbuch")

            lbl(fenster, "Doppelklick auf einen Eintrag zum Bearbeiten",
                font=FONT_SMALL, fg=TXT_SUB, bg=BG).pack()

            container = tk.Frame(fenster, bg=BG)
            container.pack(padx=20, fill="both", expand=True, pady=4)

            style = ttk.Style()
            style.theme_use("default")
            style.configure("WB.Treeview",
                background=CARD, foreground=TXT,
                fieldbackground=CARD, rowheight=24,
                font=FONT_MONO, borderwidth=0)
            style.configure("WB.Treeview.Heading",
                background=ACCENT, foreground="#fff",
                font=("Segoe UI", 10, "bold"), relief="flat")
            style.map("WB.Treeview",
                background=[("selected", ACCENT)],
                foreground=[("selected", "#fff")])

            cols = ("deutsch", "englisch")
            tree = ttk.Treeview(container, columns=cols, show="headings",
                                style="WB.Treeview", height=11)
            tree.heading("deutsch",  text="Deutsch")
            tree.heading("englisch", text="Englisch")
            tree.column("deutsch",  width=220, anchor="w", stretch=True)
            tree.column("englisch", width=220, anchor="w", stretch=True)

            sb = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=sb.set)
            tree.pack(side="left", fill="both", expand=True)
            sb.pack(side="right", fill="y")

            def tabelle_laden():
                tree.delete(*tree.get_children())
                if woerterbuch:
                    for de, en in sorted(woerterbuch.items()):
                        tree.insert("", tk.END, values=(de, en))
                else:
                    tree.insert("", tk.END, values=("(leer)", ""))

            tabelle_laden()

            def bearbeiten(event=None):
                sel = tree.selection()
                if not sel:
                    return
                alt_de = tree.item(sel[0])["values"][0]
                alt_en = tree.item(sel[0])["values"][1]

                # Bearbeitungsfenster
                popup = tk.Toplevel(fenster)
                popup.title("Vokabel bearbeiten")
                popup.geometry("340x220")
                popup.resizable(False, False)
                popup.configure(bg=BG)
                popup.grab_set()

                tk.Frame(popup, bg=ACCENT, height=3).pack(fill="x")
                lbl(popup, "✏  Vokabel bearbeiten",
                    font=FONT_HEAD, fg=ACCENT, bg=BG).pack(pady=(12, 8))

                outer_p, card_p = card_frame(popup, padx=20, pady=16)
                outer_p.pack(padx=20, fill="x")

                lbl(card_p, "Deutsch:", font=FONT_SMALL, fg=TXT_SUB, bg=CARD).pack(anchor="w")
                de_edit = entry(card_p, width=28)
                de_edit.insert(0, alt_de)
                de_edit.pack(fill="x", pady=(2, 8))

                lbl(card_p, "Englisch:", font=FONT_SMALL, fg=TXT_SUB, bg=CARD).pack(anchor="w")
                en_edit = entry(card_p, width=28)
                en_edit.insert(0, alt_en)
                en_edit.pack(fill="x", pady=(2, 0))

                meldung_p = lbl(popup, "", font=FONT_SMALL, fg=WARN, bg=BG)
                meldung_p.pack(pady=4)

                def speichern_edit():
                    neu_de = de_edit.get().strip().lower()
                    neu_en = en_edit.get().strip().lower()
                    if not neu_de or not neu_en:
                        meldung_p.config(text="⚠  Beide Felder müssen ausgefüllt sein."); return
                    if any(c.isdigit() for c in neu_de) or any(c.isdigit() for c in neu_en):
                        meldung_p.config(text="⚠  Zahlen sind nicht erlaubt."); return
                    # Alten Eintrag entfernen, neuen speichern
                    del woerterbuch[alt_de]
                    cursor.execute("DELETE FROM vokabeltrainer WHERE deutsch = ?", (alt_de,))
                    woerterbuch[neu_de] = neu_en
                    cursor.execute("INSERT INTO vokabeltrainer (deutsch, englisch) VALUES (?, ?)",
                                   (neu_de, neu_en))
                    conn.commit()
                    tabelle_laden()
                    popup.destroy()

                en_edit.bind("<Return>", lambda e: speichern_edit())

                bf_p = tk.Frame(popup, bg=BG)
                bf_p.pack(pady=4)
                btn(bf_p, "💾  Speichern", speichern_edit, primary=True, width=14).pack(side="left", padx=5)
                btn(bf_p, "Abbrechen", popup.destroy, primary=False, width=12).pack(side="left", padx=5)

                de_edit.focus_set()
                de_edit.selection_range(0, tk.END)

            tree.bind("<Double-1>", bearbeiten)

            btn(fenster, "← Zurück zum Menü", menu, primary=False, width=22).pack(pady=8)

        # ── Statistik anzeigen ─────────────────────────────────────────
        def statistik_anzeigen():
            clear()
            page_header("📊  Statistik")

            outer, card = card_frame(fenster, padx=40, pady=20)
            outer.pack(padx=50, fill="x")

            def zeile(links, rechts, fg_r=TXT):
                row = tk.Frame(card, bg=CARD)
                row.pack(fill="x", pady=5)
                lbl(row, links,  font=FONT_BODY, fg=TXT_SUB, bg=CARD).pack(side="left")
                lbl(row, rechts, font=("Segoe UI", 10, "bold"), fg=fg_r, bg=CARD).pack(side="right")
                tk.Frame(card, bg=BORDER, height=1).pack(fill="x")

            if woerter > 0:
                quote = round(zaehler / woerter * 100, 1)
                fg_q = SUCCESS if quote >= 70 else (WARN if quote >= 40 else ERROR)
            else:
                quote = None
                fg_q = TXT_SUB

            zeile("Richtig beantwortet",  str(zaehler), SUCCESS)
            zeile("Gesamt beantwortet",   str(woerter))
            zeile("Erfolgsquote",
                  f"{quote} %" if quote is not None else "Noch keine Daten",
                  fg_q)

            btn(fenster, "← Zurück zum Menü", menu, primary=False, width=22).pack(pady=16)

        # ── Vokabel löschen ────────────────────────────────────────────
        def vokabel_loeschen():
            clear()
            page_header("🗑  Vokabel löschen")

            lbl(fenster, "Wort anklicken, dann löschen:",
                font=FONT_SMALL, fg=TXT_SUB, bg=BG).pack()

            container = tk.Frame(fenster, bg=BG)
            container.pack(padx=20, fill="both", expand=True, pady=4)

            style = ttk.Style()
            style.configure("DEL.Treeview",
                background=CARD, foreground=TXT,
                fieldbackground=CARD, rowheight=24,
                font=FONT_MONO, borderwidth=0)
            style.configure("DEL.Treeview.Heading",
                background=BORDER, foreground=TXT_SUB,
                font=("Segoe UI", 10, "bold"), relief="flat")
            style.map("DEL.Treeview",
                background=[("selected", "#fde0de")],
                foreground=[("selected", ERROR)])

            cols = ("deutsch", "englisch")
            tree = ttk.Treeview(container, columns=cols, show="headings",
                                style="DEL.Treeview", height=9,
                                selectmode="browse")
            tree.heading("deutsch",  text="Deutsch")
            tree.heading("englisch", text="Englisch")
            tree.column("deutsch",  width=220, anchor="w", stretch=True)
            tree.column("englisch", width=220, anchor="w", stretch=True)

            sb = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=sb.set)
            tree.pack(side="left", fill="both", expand=True)
            sb.pack(side="right", fill="y")

            def liste_laden():
                tree.delete(*tree.get_children())
                for de, en in sorted(woerterbuch.items()):
                    tree.insert("", tk.END, values=(de, en))

            liste_laden()

            meldung = lbl(fenster, "", fg=TXT_SUB, bg=BG)
            meldung.pack(pady=3)

            def loeschen():
                sel = tree.selection()
                if not sel:
                    meldung.config(text="⚠  Bitte zuerst ein Wort auswählen.", fg=WARN); return
                wort = tree.item(sel[0])["values"][0]
                if wort in woerterbuch:
                    del woerterbuch[wort]
                    cursor.execute("DELETE FROM vokabeltrainer WHERE deutsch = ?", (wort,))
                    conn.commit()
                    meldung.config(text=f"✅  '{wort}' wurde gelöscht.", fg=SUCCESS)
                    liste_laden()
                else:
                    meldung.config(text=f"⚠  '{wort}' nicht gefunden.", fg=WARN)

            bf = tk.Frame(fenster, bg=BG)
            bf.pack(pady=4)
            btn(bf, "🗑  Löschen", loeschen, danger=True, width=16).pack(side="left", padx=6)
            btn(bf, "← Zurück",   menu, primary=False, width=14).pack(side="left", padx=6)

        # ── Programm schließen ─────────────────────────────────────────
        def programm_schliessen():
            beim_schliessen()

        # ── Menü ───────────────────────────────────────────────────────
        clear()

        tk.Frame(fenster, bg=ACCENT, height=3).pack(fill="x")

        lbl(fenster, f"👋  Hallo, {benutzername}!", font=FONT_SMALL,
            fg=TXT_SUB, bg=BG).pack(pady=(10, 0))
        lbl(fenster, "Vokabel Trainer", font=("Segoe UI", 16, "bold"),
            fg=ACCENT, bg=BG).pack(pady=(2, 4))
        trennlinie(fenster)

        outer, card = card_frame(fenster, padx=30, pady=12)
        outer.pack(padx=40, fill="x")

        menu_items = [
            "1.  Vokabel hinzufügen",
            "2.  Vokabel trainieren",
            "3.  Wörterbuch anzeigen",
            "4.  Statistik anzeigen",
            "5.  Vokabel löschen",
            "6.  Programm schließen",
        ]
        for item in menu_items:
            lbl(card, item, font=FONT_BODY, fg=TXT, bg=CARD).pack(anchor="w", pady=1)

        trennlinie(fenster)

        eingabe_frame = tk.Frame(fenster, bg=BG)
        eingabe_frame.pack(pady=4)
        lbl(eingabe_frame, "Was willst du machen?", bg=BG).pack(side="left", padx=(0, 8))
        menutext = entry(eingabe_frame, width=4)
        menutext.pack(side="left")

        fehlermeldung = lbl(fenster, "", fg=WARN, bg=BG)
        fehlermeldung.pack()

        def auswahl_pruefen():
            try:
                ergebnis = int(menutext.get())
                fehlermeldung.config(text="")
                if ergebnis == 1:   vokabel_hinzufuegen()
                elif ergebnis == 2: vokabel_trainieren()
                elif ergebnis == 3: woerterbuch_anzeigen()
                elif ergebnis == 4: statistik_anzeigen()
                elif ergebnis == 5: vokabel_loeschen()
                elif ergebnis == 6: programm_schliessen()
                else: fehlermeldung.config(text="⚠  Bitte eine Zahl zwischen 1 und 6 eingeben.")
            except ValueError:
                fehlermeldung.config(text="⚠  Bitte nur Zahlen eingeben.")

        menutext.bind("<Return>", lambda e: auswahl_pruefen())
        btn(fenster, "AUSWAHL BESTÄTIGEN", auswahl_pruefen, primary=True, width=22).pack(pady=6)

        menutext.focus_set()

    # ── Willkommensseite ───────────────────────────────────────────────
    def starte_menu():
        global benutzername
        benutzername = eingabe.get().strip() or "Benutzer"
        menu()

    clear()

    tk.Frame(fenster, bg=ACCENT, height=3).pack(fill="x")
    tk.Frame(fenster, bg=BG, height=50).pack()

    lbl(fenster, "Willkommen beim", font=FONT_BODY, fg=TXT_SUB, bg=BG).pack()
    lbl(fenster, "Vokabel Trainer", font=("Segoe UI", 20, "bold"),
        fg=ACCENT, bg=BG).pack(pady=(2, 20))

    outer, card = card_frame(fenster, padx=40, pady=24)
    outer.pack(padx=60, fill="x")

    lbl(card, "Dein Name:", font=FONT_SMALL, fg=TXT_SUB, bg=CARD).pack(anchor="w")
    eingabe = entry(card, width=28)
    eingabe.pack(fill="x", pady=(4, 0))
    eingabe.bind("<Return>", lambda e: starte_menu())

    tk.Frame(fenster, bg=BG, height=16).pack()
    btn(fenster, "▶  Starten", starte_menu, primary=True, width=18).pack()

    eingabe.focus_set()


start()
fenster.mainloop()