a = "-3.2 + 4.2 * -2 / ( -1 - 5 )"


class ShuntingYard:
    def __init__(self, expression):
        self.expression = expression
        self.liste1 = list(self.expression)
        self.liste2 = []
        self.liste4 = []
        self.output = []
        self.operators = []


    def tokenise(self):

        #gerer les virgules et les nombres négatifs
        self.liste1.append(" ")

        while len(self.liste1) > 0:
            taken = self.liste1.pop(0)
            self.liste2.append(taken)
            if taken == " ":
                if self.liste2[-1] == " ":
                    a = ((''.join(self.liste2[:-1])))
                    self.liste2 = []
                    print(a)
                    self.liste4.append(a)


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
        print(stack)
        return stack[0]

shunting_yard = ShuntingYard(a)
shunting_yard.tokenise()
shunting_yard.resultat()