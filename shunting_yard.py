zone_de_texte = "-3.2 + 4.2 * -2 / ( -1 - 5 ) "



def tokenise():

    #gerer les virgules et les nombres négatifs
    liste1 = list(zone_de_texte)
    liste2 = []
    liste4 = []

    output = []
    operators = []

    while len(liste1) > 0:
        taken = liste1.pop(0)
        liste2.append(taken)
        if taken == " ":
            if liste2[-1] == " ":
                a = ((''.join(liste2[:-1])))
                liste2 = []
                print(a)
                liste4.append(a)


    print(liste4)
    
    #diviser en deux listes
    while len(liste4) > 0:
        
        token = liste4.pop(0)
        if token in ["+", "-"]:
            while len(operators) > 0 and operators[-1] in ["+", "-", "*", "/"]:
                output.append(operators.pop())
            operators.append(token)
        elif token in ["*", "/"]:
            while len(operators) > 0 and operators[-1] in ["*", "/"]:
                output.append(operators.pop())
            operators.append(token)
        elif token == "(": 
            operators.append(token)
        elif token == ")":
            while len(operators) > 0 and operators[-1] != "(":
                output.append(operators.pop())
            if len(operators) > 0 and operators[-1] == "(":
                operators.pop()
        elif token == " ":
            pass
        else:
            output.append(token)
        """"""
        print(output)
        print(operators)


    while len(operators) > 0:
        output.append(operators.pop())  
        
tokenise()