import tkinter as tk
import shunting_yard as sy

# Fonctions appelées par les boutons

def notation_postfixe():
    # convertit en notation postfixée et met à jour l'étiquette
    expression = entree1.get()
    shunting_yard = sy.ShuntingYard(expression)
    reponse1 = shunting_yard.tokenise()
    reponse_label.config(text=f"Expression en notation postfixée : {reponse1}")


def resultat():
    # calcule le résultat et l'affiche
    expression = entree1.get()
    shunting_yard = sy.ShuntingYard(expression)
    reponse1 = shunting_yard.tokenise()
    reponse2 = shunting_yard.resultat()
    reponse_label.config(text=f"Résultat de l'expression : {reponse2}")


# Fenetre principale
fenetre = tk.Tk()
fenetre.title("Shunting yard algorithm")
fenetre.geometry("400x300")

# etiquette pour demander l'expression
etiquette1 = tk.Label(fenetre, text="Entrez une expression mathématique :")
etiquette1.pack()

# entree pour l'expression 
entree1 = tk.Entry(fenetre)
entree1.pack()

# boutton qui convertit en notation postfixée
bouton1 = tk.Button(fenetre, text="Convertir en notation postfixée", command=notation_postfixe)
bouton1.pack()

# boutton qui calcule le résultat de l'expression
bouton2 = tk.Button(fenetre, text="Calculer le résultat", command=resultat)
bouton2.pack()

# endroit ou le résultat ou la notation postfixée est affiché
reponse_label = tk.Label(fenetre, height=5, width=30)
reponse_label.pack()


fenetre.mainloop()
