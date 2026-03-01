zone_de_texte = "3 + 4 * 2 / ( 1 - 5 )"


liste1 = list(zone_de_texte)

output = []
operators = []





while len(liste1) > 0:
    
    token = liste1.pop(0)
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
    
    print(output)
    print(operators)



while len(operators) > 0:
    output.append(operators.pop())  