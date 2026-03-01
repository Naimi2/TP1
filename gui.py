import tkinter as tk

fenetre = tk.Tk()
fenetre.title("Shunting yard algorithm")

etiquette1 = tk.Label(fenetre, text="Entrez une expression mathématique :")
etiquette1.pack()

reponse_label = None

def notation_postfixe():
    global reponse_label
    expression = 2  
    #mettre ici le code pour faire le truc postfixe
    # remove old label if it exists
    try :
        if reponse_label is not None:
            reponse_label.destroy()
        reponse_label = tk.Label(fenetre, height=5, width=30)
        reponse_label.pack()
        reponse_label.config(text=f"Expression en notation postfixée : {expression}")

def resultat():
    global reponse_label
    reponse1 = 9
    #reponse ouais
    #try : #mettre un try ici genre quand ya des erreurs et tout
    if reponse_label is not None:   
        reponse_label.destroy()
    reponse_label = tk.Label(fenetre, height=5, width=30)
    reponse_label.pack()
    reponse_label.config(text=f"Résultat de l'expression : {reponse1}")

entree1 = tk.Entry(fenetre)
entree1.pack()

bouton1 = tk.Button(fenetre, text="Convertir en notation postfixée", command=notation_postfixe)
bouton1.pack()

bouton2 = tk.Button(fenetre, text="Calculer le résultat", command=resultat)
bouton2.pack()

a = entree1.get()


fenetre.mainloop()