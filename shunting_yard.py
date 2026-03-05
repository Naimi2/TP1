# exemple d'expression pour tests (contient un caractère invalide)


class ShuntingYard:
    def __init__(self, expression):
        self.expression = expression
        self.liste1 = list(self.expression)  # chars à analyser
        self.liste2 = []  # buffer pour chiffres
        self.liste4 = [" "]  # tokens produits
        self.output = []  # sortie postfixée
        self.operators = []  # pile d'opérateurs

    def tokenise(self):
        # sépare les chiffres et les opérateurs en tokens, gère les nombres négatifs/décimaux
        self.liste1.append(" ")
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
                return "Expression mathématique invalide."

        # algorithme de Shunting Yard pour convertir en notation postfixée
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

        while len(self.operators) > 0:
            self.output.append(self.operators.pop())

        self.output = self.output + self.operators

        return self.output

    def resultat(self):
        # calcule le résultat à partir de la liste postfixée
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

            return result
        except ValueError as e:
            return "Expression mathématique invalide."
        except ZeroDivisionError:
            return "Imposssible de diviser par zéro."
        except IndexError:
            return "Expression mathématique invalide."


def tokenize(expression: str) -> list[str]:
    shunting_yard = ShuntingYard(expression)
    return shunting_yard.tokenise()

def infix_to_postfix(tokens: list[str]) -> list[str]:
    shunting_yard = ShuntingYard("")
    shunting_yard.liste4 = tokens
    return shunting_yard.tokenise()

def evaluate_postfix(tokens: list[str]) -> float:
    shunting_yard = ShuntingYard("")
    shunting_yard.output = tokens
    return shunting_yard.resultat()

