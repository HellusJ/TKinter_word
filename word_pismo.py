import tkinter as tk
from tkinter import ttk
from tkinter import colorchooser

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

# fonty
fonty = ["Arial", "Times New Roman", "Courier New", "Verdana", "Helvetica", "Comic Sans MS"]
vybrany_font = tk.StringVar(value=fonty[0])
font_optionmenu = tk.OptionMenu(ramec_font, vybrany_font, *fonty)
font_optionmenu.grid(row=1, column=0, padx=3, pady=3)

# rez pisma
rezpisma = ["Obyčejné", "Tučné", "Kurzíva", "Tučné kurzíva"]
vybrany_rezpisma = tk.StringVar(value=rezpisma[0])
rez_optionmenu = tk.OptionMenu(ramec_font, vybrany_rezpisma, *rezpisma)
rez_optionmenu.grid(row=1, column=1, padx=3, pady=3)

# velikost
velikost_spinbox = tk.Spinbox(ramec_font, from_=8, to=20, width=5)
velikost_spinbox.grid(row=1, column=2, padx=3, pady=3)

# barva
def vyber_barvu():
    barva = colorchooser.askcolor(title="Vyber barvu")
    barva_button.config(fg=barva[1])

barva_button = tk.Button(ramec_font, text="Barva", command=vyber_barvu, width=10)
barva_button.grid(row=3, column=0, padx=3, pady=3)

# styl podtrzeni
styl_podtrzeni = ["Žádné", "Podtržené", "Dvojité podtržení"]
vybrany_styl_podtrzeni = tk.StringVar(value=styl_podtrzeni[0])
styl_optionmenu = tk.OptionMenu(ramec_font, vybrany_styl_podtrzeni, *styl_podtrzeni)
styl_optionmenu.grid(row=3, column=1, padx=3, pady=3)

notebook.pack(expand=True, fill="both")
root.mainloop()