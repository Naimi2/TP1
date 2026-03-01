a = "3$2+4.2*-2/(-1-5"


class ShuntingYard:
    def __init__(self, expression):
        self.expression = expression
        self.liste1 = list(self.expression)
        self.liste2 = []
        self.liste3 = []
        self.liste4 = [" "]
        self.output = []
        self.operators = []


    def tokenise(self):

        #gerer les virgules et les nombres négatifs

        self.liste1.append(" ")
        print(self.liste1)
        while len(self.liste1) > 0:
            taken = self.liste1.pop(0)
            if taken in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "."]:
                self.liste2.append(taken)
            elif taken in ["+", "*", "/", "(", ")", " "]:
                if len(self.liste2) > 0:
                    a = ("".join(self.liste2))
                    self.liste2 = []
                    self.liste4.append(a)
                self.liste4.append(taken)
            elif taken == "-":
                if not self.liste2 or self.liste2[-1] in "+-*/( ":
                    self.liste2.append(taken)
                else:
                    a = "".join(self.liste2)
                    self.liste2 = []
                    self.liste4.append(a)
                    self.liste4.append(taken)
            else:
                return "Veuillez entrer une expression mathématique valide."

        print(self.liste4)

        #diviser en deux listes
        while len(self.liste4) > 0:
            
            token = self.liste4.pop(0)
            if token in ["+", "-"]:
                while len(self.operators) > 0 and self.operators[-1] in ["+", "-", "*", "/"]:
                    self.output.append(self.operators.pop())
                self.operators.append(token)
            elif token in ["*", "/"]:
                while len(self.operators) > 0 and self.operators[-1] in ["*", "/"]:
                    self.output.append(self.operators.pop())
                self.operators.append(token)
            elif token == "(": 
                self.operators.append(token)
            elif token == ")":
                while len(self.operators) > 0 and self.operators[-1] != "(":
                    self.output.append(self.operators.pop())
                if len(self.operators) > 0 and self.operators[-1] == "(":
                    self.operators.pop()
            elif token == " ":
                pass
            else:
                self.output.append(token)
            print(self.output)
            print(self.operators)


        while len(self.operators) > 0:
            self.output.append(self.operators.pop())

        self.output = self.output + self.operators
        print(self.output)
        
        return self.output

    def resultat(self):
        #resultat de l'opération
        output = self.output
        stack = []
        try:
            for token in output:
                if token in ["+", "-", "*", "/"]:
                    b = stack.pop()
                    a = stack.pop()
                    if token == "+":
                        stack.append(a + b)
                    elif token == "-":
                        stack.append(a - b)
                    elif token == "*":
                        stack.append(a * b)
                    elif token == "/":
                        stack.append(a / b)
                else:
                    stack.append(float(token))
            result = round(stack[0], 2)
            print(result)
            return result
        except ValueError as e:
            print(f"Erreur: {e}")
            return "Veuillez entrer une expression mathématique valide."
        except ZeroDivisionError:
            print("Erreur : Division par zéro.")
            return "Imposssible de diviser par zéro."
        except IndexError:
            print("Erreur : Expression mathématique invalide.")
            return "Caractères invalides ou expression incomplète."
               


shunting_yard = ShuntingYard(a)

shunting_yard.tokenise()
shunting_yard.resultat()
shunting_yard.__str__()