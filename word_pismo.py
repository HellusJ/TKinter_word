import tkinter as tk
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

    if cb1_var.get() == 1:
        novy_rez += "overstrike "
    if cb2_var3.get() == 1:
        global textos
        textos = textos.upper()
    if cb2_var3.get() == 0:
        textos = "Náhled Písma"
    if cb_var4.get() == 1:
        textos = ""
        
    text_priklad.config(text=textos, font=(vybrany_font.get(), velikost_spinbox.get(), novy_rez), fg=hex, underline=vybrany_styl_podtrzeni_val)

def velikost_pisma(*args):
    zmena_rezu_pisma()

def font_change(*args):
    zmena_rezu_pisma()

def underline_change(*args):
    zmena_rezu_pisma()

def přeškrtnuté_change(*args):
    zmena_rezu_pisma()

def uppercase_change(*args):
    zmena_rezu_pisma()

def skryte_change(*args):
    zmena_rezu_pisma()

root = tk.Tk()
root.title("Písmo")
root.minsize(500, 480)
root.maxsize(500, 480)

ramec_font = tk.Frame(root)
ramec_font.pack(pady=20)

#nadpisy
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

#fonty
fonty = ["Arial", "Times New Roman", "Courier New", "Verdana", "Comic Sans MS"]
vybrany_font = tk.StringVar(value=fonty[0])
font_optionmenu = tk.OptionMenu(ramec_font, vybrany_font, *fonty, command=font_change)
font_optionmenu.grid(row=1, column=0, padx=3, pady=3)

#rez pisma
rezpisma = ["Obyčejné", "Tučné", "Kurzíva", "Tučné kurzíva"]
vybrany_rezpisma = tk.StringVar(value=rezpisma[0])
rez_optionmenu = tk.OptionMenu(ramec_font, vybrany_rezpisma, *rezpisma, command=zmena_rezu_pisma)
rez_optionmenu.grid(row=1, column=1, padx=3, pady=3)

#velikost
velikost_spinbox = tk.Spinbox(ramec_font, from_=8, to=20, width=5, command=velikost_pisma)
velikost_spinbox.grid(row=1, column=2, padx=3, pady=3)

#barva
barva_button = tk.Button(ramec_font, text="Barva", command=vyber_barvu, width=10)
barva_button.grid(row=3, column=0, padx=3, pady=3)

#styl podtrzeni
styl_podtrzeni = ["Žádné", "Podtržené"]
vybrany_styl_podtrzeni = tk.StringVar(value=styl_podtrzeni[0])
styl_optionmenu = tk.OptionMenu(ramec_font, vybrany_styl_podtrzeni, *styl_podtrzeni, command=underline_change)
styl_optionmenu.grid(row=3, column=1, padx=3, pady=3)

#barva podtrzeni - tkinteru neumi barvu podtrzeni tak jsem sem dal aspon tlacitko s barvou
barva_podtrzeni_button = tk.Button(ramec_font, text="Barva", command=vyber_barvu2, width=10)
barva_podtrzeni_button.grid(row=3, column=2, padx=3, pady=3)

#stav tlacitka
def aktualizovat_stav_barvy(*args):
    if vybrany_styl_podtrzeni.get() == "Žádné":
        barva_podtrzeni_button.config(state="disabled")
    else:
        barva_podtrzeni_button.config(state="normal")
vybrany_styl_podtrzeni.trace("w", aktualizovat_stav_barvy)
aktualizovat_stav_barvy()

#-------STYL-----
#prvni
cb1_var = tk.IntVar(value=0)
cb1 = tk.Checkbutton(ramec_font, text="Přeškrtnuté", variable=cb1_var, command=přeškrtnuté_change)
cb1.grid(row=4, column=0, padx=1, pady=1)

#druhe
cb2_var3 = tk.IntVar(value=0)
cb2__ = tk.Checkbutton(ramec_font, text="Všechna velká", variable=cb2_var3, command=uppercase_change)
cb2__.grid(row=4, column=2, padx=1, pady=1)

#poseldni checkbutton - skryte
cb_var4 = tk.IntVar(value=0)
cb4 = tk.Checkbutton(ramec_font, text="Skryté", variable=cb_var4, command=skryte_change)
cb4.grid(row=5, column=0, padx=1, pady=1)

#vytvoreni labelu s puvodnim textem a fontem
textos = "Náhled Písma"
text_priklad = tk.Label(ramec_font, text=textos, font=("Arial", 8))
text_priklad.grid(row=7, column=1, padx=2, sticky="w")

root.mainloop()

