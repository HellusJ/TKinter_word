import tkinter as tk
from tkinter import ttk, Label
from tkinter import colorchooser

hex = "#000000"
def vyber_barvu():
    global hex
    barva = colorchooser.askcolor(title="Vyber barvu")
    barva_button.config(fg=barva[1])
    hex = barva[1]
    zmena_rezu_pisma()

def vyber_barvu2():
    barva2 = colorchooser.askcolor(title="Vyber barvu")
    barva_podtrzeni_button.config(fg=barva2[1])
    hex2 = barva2[1]
    
def zmena_rezu_pisma(*args):
      
    novy_rez = ""
    if vybrany_rezpisma.get() == "Tučné":
        novy_rez += "bold "
    if vybrany_rezpisma.get() == "Kurzíva":
        novy_rez += "italic "
    if vybrany_rezpisma.get() == "Tučné kurzíva":
        novy_rez += "bold italic "

    if vybrany_styl_podtrzeni.get() == "Podtržené":
        vybrany_styl_podtrzeni_val = 0
    if vybrany_styl_podtrzeni.get() == "Žádné":
        vybrany_styl_podtrzeni_val = -1

    text_priklad.config(font=(vybrany_font.get(), velikost_spinbox.get(), novy_rez), fg=hex, underline=vybrany_styl_podtrzeni_val)

def velikost_pisma(*args):
    zmena_rezu_pisma()

def font_change(*args):
    zmena_rezu_pisma()

def underline_change(*args):
    zmena_rezu_pisma()

root = tk.Tk()
root.title("Písmo")
root.minsize(500, 480)
root.maxsize(500, 480)

notebook = ttk.Notebook(root)
tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)

notebook.add(tab1, text="Písmo")
notebook.add(tab2, text="Upřesnit")

ramec_font = tk.Frame(tab1)
ramec_font.pack(pady=20)

# nadpisy
nadpis1 = tk.Label(ramec_font, text="Písmo:")
nadpis1.grid(row=0, column=0, padx=2)

nadpis2 = tk.Label(ramec_font, text="Řez písma:")
nadpis2.grid(row=0, column=1, padx=2)

nadpis3 = tk.Label(ramec_font, text="Velikost:")
nadpis3.grid(row=0, column=2, padx=2)

nadpis4 = tk.Label(ramec_font, text="Barva písma:")
nadpis4.grid(row=2, column=0, padx=2)

nadpis5 = tk.Label(ramec_font, text="Styl podtržení:")
nadpis5.grid(row=2, column=1, padx=2)

nadpis6 = tk.Label(ramec_font, text="Barva podtržení:")
nadpis6.grid(row=2, column=2, padx=2)

# fonty
fonty = ["Arial", "Times New Roman", "Courier New", "Verdana", "Comic Sans MS"]
vybrany_font = tk.StringVar(value=fonty[0])
font_optionmenu = tk.OptionMenu(ramec_font, vybrany_font, *fonty, command=font_change)
font_optionmenu.grid(row=1, column=0, padx=3, pady=3)

# rez pisma
rezpisma = ["Obyčejné", "Tučné", "Kurzíva", "Tučné kurzíva"]
vybrany_rezpisma = tk.StringVar(value=rezpisma[0])
rez_optionmenu = tk.OptionMenu(ramec_font, vybrany_rezpisma, *rezpisma, command=zmena_rezu_pisma)
rez_optionmenu.grid(row=1, column=1, padx=3, pady=3)

# velikost
velikost_spinbox = tk.Spinbox(ramec_font, from_=8, to=20, width=5, command=velikost_pisma)
velikost_spinbox.grid(row=1, column=2, padx=3, pady=3)

# barva
barva_button = tk.Button(ramec_font, text="Barva", command=vyber_barvu, width=10)
barva_button.grid(row=3, column=0, padx=3, pady=3)

# styl podtrzeni
styl_podtrzeni = ["Žádné", "Podtržené"]
vybrany_styl_podtrzeni = tk.StringVar(value=styl_podtrzeni[0])
styl_optionmenu = tk.OptionMenu(ramec_font, vybrany_styl_podtrzeni, *styl_podtrzeni, command=underline_change)
styl_optionmenu.grid(row=3, column=1, padx=3, pady=3)

#barva podtrzeni
barva_podtrzeni_button = tk.Button(ramec_font, text="Barva", command=vyber_barvu2, width=10)
barva_podtrzeni_button.grid(row=3, column=2, padx=3, pady=3)

# stav tlacitka
def aktualizovat_stav_barvy(*args):
    if vybrany_styl_podtrzeni.get() == "Žádné":
        barva_podtrzeni_button.config(state="disabled")
    else:
        barva_podtrzeni_button.config(state="normal")
vybrany_styl_podtrzeni.trace("w", aktualizovat_stav_barvy)
aktualizovat_stav_barvy()

# -------STYL--------
#prvni dve
cb1_var = tk.IntVar(value=0)
cb2_var = tk.IntVar(value=0)

def kontrola():
    if cb1_var.get() == 1:
        cb2_var.set(0)
    elif cb2_var.get() == 1:
        cb1_var.set(0)

cb1 = tk.Checkbutton(ramec_font, text="Přeškrtnuté", variable=cb1_var, command=kontrola)
cb1.grid(row=4, column=0, padx=1, pady=1)

cb2 = tk.Checkbutton(ramec_font, text="Dvojité přeškrtnuté", variable=cb2_var, command=kontrola)
cb2.grid(row=5, column=0, padx=1, pady=1)

# druhe dve
cb1_var2 = tk.IntVar(value=0)
cb2_var2 = tk.IntVar(value=0)

def kontrola2():
    if cb1_var2.get() == 1:
        cb2_var2.set(0)
    elif cb2_var2.get() == 1:
        cb1_var2.set(0)

cb1_ = tk.Checkbutton(ramec_font, text="Horní index", variable=cb1_var2, command=kontrola2)
cb1_.grid(row=6, column=0, padx=1, pady=1)

cb2_ = tk.Checkbutton(ramec_font, text="Dolní index", variable=cb2_var2, command=kontrola2)
cb2_.grid(row=7, column=0, padx=1, pady=1)

notebook.pack(expand=True, fill="both")

# treti dve
cb1_var3 = tk.IntVar(value=0)
cb2_var3 = tk.IntVar(value=0)

def kontrola3():
    if cb1_var3.get() == 1:
        cb2_var3.set(0)
    elif cb2_var3.get() == 1:
        cb1_var3.set(0)

cb1__ = tk.Checkbutton(ramec_font, text="Kapitálky", variable=cb1_var3, command=kontrola3)
cb1__.grid(row=4, column=2, padx=1, pady=1)

cb2__ = tk.Checkbutton(ramec_font, text="Všechna velká", variable=cb2_var3, command=kontrola3)
cb2__.grid(row=5, column=2, padx=1, pady=1)

#poseldni checkbutton - skryte
cb_var4 = tk.IntVar(value=0)
cb4 = tk.Checkbutton(ramec_font, text="Skryté", variable=cb_var4)
cb4.grid(row=6, column=2, padx=1, pady=1)

# Vytvoření labelu s původním textem a fontem
text_priklad = tk.Label(ramec_font, text="Náhled Písma", font=("Arial", 8))
text_priklad.grid(row=8, column=1, padx=2, sticky="w")

notebook.pack(expand=True, fill="both")
root.mainloop()
