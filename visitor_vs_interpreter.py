
# ====================================
# PATRÓN INTERPRETER
# ====================================

class Expresion:
    """Clase base para todas las expresiones"""
    def interpretar(self):
        raise NotImplementedError("Debe implementar interpretar()")

class Numero(Expresion):
    """Expresión para números enteros"""
    def __init__(self, valor):
        self.valor = valor
    
    def interpretar(self):
        return self.valor
    
    def __str__(self):
        return str(self.valor)

class Suma(Expresion):
    """Expresión para suma: izquierda + derecha"""
    def __init__(self, izquierda, derecha):
        self.izquierda = izquierda
        self.derecha = derecha
    
    def interpretar(self):
        return self.izquierda.interpretar() + self.derecha.interpretar()
    
    def __str__(self):
        return f"({self.izquierda} + {self.derecha})"

class Multiplicacion(Expresion):
    """Expresión para multiplicación: izquierda * derecha"""
    def __init__(self, izquierda, derecha):
        self.izquierda = izquierda
        self.derecha = derecha
    
    def interpretar(self):
        return self.izquierda.interpretar() * self.derecha.interpretar()
    
    def __str__(self):
        return f"({self.izquierda} * {self.derecha})"

# ====================================
# PATRÓN VISITOR
# ====================================

class NodoVisitor:
    """Clase base para nodos en patrón Visitor"""
    def accept(self, visitor):
        raise NotImplementedError("Debe implementar accept()")

class NumeroVisitor(NodoVisitor):
    """Nodo número para patrón Visitor"""
    def __init__(self, valor):
        self.valor = valor
    
    def accept(self, visitor):
        return visitor.visit_numero(self)
    
    def __str__(self):
        return str(self.valor)

class SumaVisitor(NodoVisitor):
    """Nodo suma para patrón Visitor"""
    def __init__(self, izquierda, derecha):
        self.izquierda = izquierda
        self.derecha = derecha
    
    def accept(self, visitor):
        return visitor.visit_suma(self)
    
    def __str__(self):
        return f"({self.izquierda} + {self.derecha})"

class MultiplicacionVisitor(NodoVisitor):
    """Nodo multiplicación para patrón Visitor"""
    def __init__(self, izquierda, derecha):
        self.izquierda = izquierda
        self.derecha = derecha
    
    def accept(self, visitor):
        return visitor.visit_multiplicacion(self)
    
    def __str__(self):
        return f"({self.izquierda} * {self.derecha})"

# VISITORS CONCRETOS
class Visitor:
    """Clase base para todos los visitors"""
    def visit_numero(self, nodo):
        raise NotImplementedError()
    
    def visit_suma(self, nodo):
        raise NotImplementedError()
    
    def visit_multiplicacion(self, nodo):
        raise NotImplementedError()

class EvaluadorVisitor(Visitor):
    """Visitor equivalente al método interpretar() original"""
    
    def visit_numero(self, nodo):
        return nodo.valor
    
    def visit_suma(self, nodo):
        izq = nodo.izquierda.accept(self)
        der = nodo.derecha.accept(self)
        return izq + der
    
    def visit_multiplicacion(self, nodo):
        izq = nodo.izquierda.accept(self)
        der = nodo.derecha.accept(self)
        return izq * der

class FormateadorVisitor(Visitor):
    """Visitor que formatea la expresión con paréntesis claros"""
    
    def visit_numero(self, nodo):
        return str(nodo.valor)
    
    def visit_suma(self, nodo):
        izq = nodo.izquierda.accept(self)
        der = nodo.derecha.accept(self)
        return f"[{izq} + {der}]"
    
    def visit_multiplicacion(self, nodo):
        izq = nodo.izquierda.accept(self)
        der = nodo.derecha.accept(self)
        return f"[{izq} * {der}]"

class ContadorOperacionesVisitor(Visitor):
    """Visitor que cuenta cuántas operaciones hay"""
    
    def visit_numero(self, nodo):
        return 0  # Los números no son operaciones
    
    def visit_suma(self, nodo):
        izq = nodo.izquierda.accept(self)
        der = nodo.derecha.accept(self)
        return 1 + izq + der  # 1 suma + operaciones de los hijos
    
    def visit_multiplicacion(self, nodo):
        izq = nodo.izquierda.accept(self)
        der = nodo.derecha.accept(self)
        return 1 + izq + der  # 1 multiplicación + operaciones de los hijos

def demo_interpreter():
    print("PATRÓN INTERPRETER:")
    print("=" * 30)
    
    # Crear expresión: (2 + 3) * 4
    expr = Multiplicacion(
        Suma(Numero(2), Numero(3)),
        Numero(4)
    )
    
    print(f"Expresión: {expr}")
    resultado = expr.interpretar()
    print(f"Resultado: {resultado}")
    print()

def demo_visitor():
    print("PATRÓN VISITOR:")
    print("=" * 30)
    
    # Crear la misma expresión: (2 + 3) * 4
    expr = MultiplicacionVisitor(
        SumaVisitor(NumeroVisitor(2), NumeroVisitor(3)),
        NumeroVisitor(4)
    )
    
    print(f"Expresión: {expr}")
    
    # Aplicar diferentes visitors
    evaluador = EvaluadorVisitor()
    formateador = FormateadorVisitor()
    contador = ContadorOperacionesVisitor()
    
    resultado = expr.accept(evaluador)
    formato = expr.accept(formateador)
    operaciones = expr.accept(contador)
    
    print(f"Resultado: {resultado}")
    print(f"Formato: {formato}")
    print(f"Total operaciones: {operaciones}")
    print()

# Parser adaptado para crear árboles Visitor
class VisitorParser:
    """Parser que crea árboles con nodos Visitor"""
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
    
    def parse(self):
        return self.expression()
    
    def expression(self):
        left = self.term()
        
        while self.pos < len(self.tokens):
            if self.tokens[self.pos] == '+':
                self.pos += 1
                right = self.term()
                left = SumaVisitor(left, right)
            else:
                break
        
        return left
    
    def term(self):
        left = self.factor()
        
        while self.pos < len(self.tokens):
            if self.tokens[self.pos] == '*':
                self.pos += 1
                right = self.factor()
                left = MultiplicacionVisitor(left, right)
            else:
                break
        
        return left
    
    def factor(self):
        if self.tokens[self.pos] == '(':
            self.pos += 1
            expr = self.expression()
            self.pos += 1
            return expr
        else:
            num = int(self.tokens[self.pos])
            self.pos += 1
            return NumeroVisitor(num)

def tokenize(expresion):
    """Misma función de tokenización"""
    tokens = []
    i = 0
    while i < len(expresion):
        char = expresion[i]
        if char.isspace():
            i += 1
        elif char.isdigit():
            num = ""
            while i < len(expresion) and expresion[i].isdigit():
                num += expresion[i]
                i += 1
            tokens.append(num)
        elif char in "+-*/()":
            tokens.append(char)
            i += 1
        else:
            i += 1
    return tokens

def calcular_visitor(expresion_texto):
    """Función principal usando patrón Visitor"""
    tokens = tokenize(expresion_texto)
    parser = VisitorParser(tokens)
    expresion = parser.parse()
    
    # Aplicar diferentes visitors
    evaluador = EvaluadorVisitor()
    formateador = FormateadorVisitor()
    contador = ContadorOperacionesVisitor()
    
    resultado = expresion.accept(evaluador)
    formato = expresion.accept(formateador)
    operaciones = expresion.accept(contador)
    
    print(f"Expresión: {expresion_texto}")
    print(f"Tokens: {tokens}")
    print(f"Resultado: {resultado}")
    print(f"Formato: {formato}")
    print(f"Operaciones: {operaciones}")

if __name__ == "__main__":
    demo_interpreter()
    demo_visitor()
    
    print("Probando parser con Visitor:")
    print("-" * 30)
    
    # Solo un ejemplo consistente con las demos anteriores
    ejemplo = "(2 + 3) * 4"
    calcular_visitor(ejemplo)