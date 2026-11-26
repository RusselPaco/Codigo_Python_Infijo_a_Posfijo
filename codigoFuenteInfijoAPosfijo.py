def infijo_a_postfijo(expresion):
    # Definición de precedencias (a mayor valor, mayor prioridad)
    precedencia = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    asociatividad_derecha = {'^'}
    pila = [] # Almacena operadores y paréntesis
    salida = [] # Resultado en notación postfijo

    # Remover espacios en blanco para procesar caracteres limpios
    tokens = expresion.replace(" ", "")

    for token in tokens:
    # Caso 1: El token es un operando (Letra o Número)
        if token.isalnum():
            salida.append(token)
            

    # Caso 2: Paréntesis de apertura
        elif token == '(':
            pila.append(token)

    # Caso 3: Paréntesis de cierre
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
                
            if pila and pila[-1] == '(':
                pila.pop() # Eliminar el '(' residual

        # Caso 4: El token es un operador
        elif token in precedencia:
            while (
                pila
                and pila[-1] != '('
                and (
                precedencia[pila[-1]] > precedencia[token]
                or (
                precedencia[pila[-1]] == precedencia[token]
                and token not in asociatividad_derecha
                )
                )
                ):
                salida.append(pila.pop())
                
            pila.append(token)

    # Vaciar los elementos restantes de la pila
    while pila:
        salida.append(pila.pop())

    return "".join(salida)


def postfijo_a_cuartetos(expresion_postfija):
    operadores = {'+', '-', '*', '/', '^', '>'}
    tokens = expresion_postfija.replace(" ", "")
    pila = []
    cuartetos = []
    contador = 1

    for token in tokens:
        
        if token.isalnum():
            pila.append({"texto": token, "fila": None})


        elif token in operadores:
            op2 = pila.pop()
            op1 = pila.pop()
            resultado = f"R{contador}"
            fila_actual = contador

            desc_op1 = (
            f"F[{op1['fila']},4] à {op1['texto']}"
            if op1["fila"] is not None
            else op1["texto"]
            )
            desc_op2 = (
            f"F[{op2['fila']},4] à {op2['texto']}"
            if op2["fila"] is not None
            else op2["texto"]
            )

            cuartetos.append((token, desc_op1, desc_op2, resultado))
            pila.append({"texto": resultado, "fila": fila_actual})
            contador += 1

    return cuartetos
# Pruebas de ejecución
if __name__ == "__main__":

    postfijo = "A B * C + A D 2 ^ - >"
    cuartetos = postfijo_a_cuartetos(postfijo)

    print(f"{'Operador':<10} {'Operando1':<18} {'Operando2':<18} {'Resultado':<10}")
    print("-" * 60)
    for op, o1, o2, res in cuartetos:
        print(f"{op:<10} {o1:<18} {o2:<18} {res:<10}")