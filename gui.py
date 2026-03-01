import tkinter as tk
import shunting_yard as sy

def notation_postfixe():
    expression = entree1.get()
    shunting_yard = sy.ShuntingYard(expression)
    reponse1 = shunting_yard.tokenise()
    print(reponse1)
    #mettre ici le code pour faire le truc postfixe
    reponse_label.config(text=f"Expression en notation postfixée : {reponse1}")

def resultat():
    expression = entree1.get()
    shunting_yard = sy.ShuntingYard(expression)
    reponse1 = shunting_yard.tokenise()
    reponse2 = shunting_yard.resultat()
    #reponse ouais
    #try : #mettre un try ici genre quand ya des erreurs et tout
    reponse_label.config(text=f"Résultat de l'expression : {reponse2}")

fenetre = tk.Tk()
fenetre.title("Shunting yard algorithm")

etiquette1 = tk.Label(fenetre, text="Entrez une expression mathématique :")
etiquette1.pack()

entree1 = tk.Entry(fenetre)
entree1.pack()

bouton1 = tk.Button(fenetre, text="Convertir en notation postfixée", command=notation_postfixe)
bouton1.pack()

bouton2 = tk.Button(fenetre, text="Calculer le résultat", command=resultat)
bouton2.pack()

reponse_label = tk.Label(fenetre, height=5, width=30)
reponse_label.pack()

a = entree1.get()


fenetre.mainloop()