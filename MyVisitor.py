# -------------------- Estructura basica e importacion del parser generado por antlr --------------------
from RuParser import RuParser
from RuVisitor import RuVisitor

# Esta clase nos sirve para manejar el return
class ReturnValue(Exception):
    def __init__(self, value):
        self.value = value

class MyVisitor(RuVisitor):
    def __init__(self):
        self.memory = {}  # Esto es para las variables globales o las locales
        self.functions = {}  # Esto es para almacenar funciones definidas
        self.call_stack = [] # Esto es para soportar variables locales por llamada
    """
    Visitor personalizado que se obtuvo de RuVisitor generado por antlr 
    Tiene todos los metodos para cada sentencia como if's, while's y funciones


    self.visit fue generado en la clase base (RuVisitor) de antlr y determina que metodo especifico llamar basandose en el contexto ctx. visitALGO
    si visitALGO no existe entonces visita a children (visitChildren)
    Ademas:
    ctx: contiene la informacion sobre la variable encontrada en el arbol del analisis sintactico (contexto)
    tipos de clases por antlr como RuParser.ALGO: son generadas automaticamente por antlr que son en si el nodo de una variable
    "continua procesando los hijos de este nodo"
    """



    # -------------------- Implementacion de las funciones para las sentencias if, while, funciones, expresiones etc --------------------
    def visitPrograma(self, ctx):
        return self.visitChildren(ctx) # root, visita a los hijos    o quiza no...


# Funcion para ejecutar las sentencias en un bloque
    def visitBloque(self, ctx):
        for stmt in ctx.sentencia(): # obtiene todas las sentencias de un bloque y las visita/ejecuta en orden
            self.visit(stmt)

    # Funcion para asignacion de variable
    def visitAsignacion(self, ctx):
        var_name = ctx.ID().getText() # nombre variable token ID
        value = self.visit(ctx.expr()) # evalua la expreision
        self.set_variable(var_name, value) # asigna el valor a la variable
        return value

    # Funcion para la impresion
    def visitImprimir(self, ctx):
        value = self.visit(ctx.expr()) # evalua la expreision
        print(value)
        return value

    # Funcion para expresion atomica (int, float, id, string etc)
    def visitAtomExpr(self, ctx):
        return self.visit(ctx.atomo()) # obtiene al atomo actual y se redirige a la funcion de visita correspondiente al tipo de atomo

    # Funcion para int y float
    def visitNumberAtom(self, ctx):
        if ctx.INT(): # if int o float. Convierte el texto del token al correspondiente
            return int(ctx.INT().getText())
        else:
            return float(ctx.FLOAT().getText())

    # Funcion para ids de las variables
    def visitIdAtom(self, ctx):
        var_name = ctx.ID().getText() # obtiene el nombre (id) de la variable
        return self.memory.get(var_name, 0) # busca si es local o global

    # Funcion para suma y resta
    def visitAditivaExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.op.type == RuParser.MAS: # if tipo de operador + ó -
            return left + right # suma
        else:
            return left - right # resta

    # Funcion para multiplicacion y division
    def visitMultiplicacionExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.op.type == RuParser.MULT: # if tipo de operador * ó /
            return left * right # multiplicacion
        else:
            return left / right # division

    # Funcion para strings
    def visitStringAtom(self, ctx):
        return ctx.STRING().getText()[1:-1] # obtiene el texto del string (antlr) y quita las comillas. slicing desde 1 hasta -1

# Funcion para operadores <,>,<=,>=
    def visitRelacionalExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.op.type # tipo de operador

        if op == RuParser.MAYORQ:
            return left > right
        elif op == RuParser.MENORQ:
            return left < right
        elif op == RuParser.MAYIG:
            return left >= right
        elif op == RuParser.MENIG:
            return left <= right
        else:
            print(f"Operador relacional desconocido: {ctx.op.text} ({op})")
            return False

    # Funcion para while
    def visitSentencia_while(self, ctx):
        while self.visit(ctx.expr()): # mientras el contexto (condicion) verdadero
            self.visit(ctx.bloque_de_sentencia()) # ejecuta el bloque (lo que este dentro del while)

    # Funcion para sentencias
    def visitBloque_de_sentencia(self, ctx):
        # Si el bloque contiene varias sentencias
        if ctx.bloque():
            return self.visit(ctx.bloque())
        else:
            # Si es solo una sentencia
            return self.visit(ctx.sentencia())

    # Funcion para if
    def visitSentencia_if(self, ctx):
        n = len(ctx.bloque_condicional()) # numero de condiciones
        for i in range(n):
            condicion = self.visit(ctx.bloque_condicional(i).expr()) # evaluar las i... condiciones
            if condicion:
                self.visit(ctx.bloque_condicional(i).bloque_de_sentencia()) # se ejecuta si la condicion es true
                return

        if ctx.ELSE(): # bloque else
            self.visit(ctx.bloque_de_sentencia())

    # Funcion para for
    def visitSentencia_for(self, ctx):
        if ctx.asignacion(0) is not None: # inicializacion (i=0)
            self.visit(ctx.asignacion(0))

        while self.visit(ctx.expr()): # condicion (i<10)
            self.visit(ctx.bloque_de_sentencia())

            if ctx.asignacion(1) is not None: # paso (i++)
                self.visit(ctx.asignacion(1))


 # Declarar función: guardar AST del bloque y parámetros
    def visitFuncion(self, ctx):
        func_name = ctx.ID().getText() # nombre de la funcion
        params = []
        if ctx.parametros():
            params = [p.getText() for p in ctx.parametros().parametro()] # lista de nombres de parametros
        self.functions[func_name] = { # guardar la funcion
            'params': params, # parametros de la funcion
            'block': ctx.bloque_de_sentencia(), # cuerpo de la funcion
        }
        return None

    # Llamar función
    def visitLlamada_funcion(self, ctx):
        func_name = ctx.ID().getText() # nombre de la funcion
        func = self.functions.get(func_name) # se obtiene la definicion de la funcion
        if not func:
            raise Exception(f"Función '{func_name}' no definida")

        # Evaluar argumentos
        args = []
        if ctx.argumentos():
            args = [self.visit(expr) for expr in ctx.argumentos().expr()]

        # Crear contexto local para la función
        local_vars = dict(zip(func['params'], args))
        self.call_stack.append(local_vars)

        # Ejecutar bloque de función
        try:
            self.visit(func['block'])
        except ReturnValue as rv:
            self.call_stack.pop()
            return rv.value

        self.call_stack.pop()
        return None

    # Variables locales primero, luego globales
    def get_variable(self, name):
        if self.call_stack: # si la pila no esta vacia y hay algo (si hay contexto local)
            local_vars = self.call_stack[-1] # acceder al ultimo contexto, -1 es el contexto mas reciente
            if name in local_vars: # buscar la variable local de la pila
                return local_vars[name] # si existe se devuelve su valor
        return self.memory.get(name, 0) # si no entonces devuelve 0

    # Funcion para asignar valores a variables
    def set_variable(self, name, value):
        if self.call_stack: # si hay contexto local
            local_vars = self.call_stack[-1]
            if name in local_vars:
                local_vars[name] = value # si la variable local existe, se actualiza con el valor actual
                return
        self.memory[name] = value # si no hay local entonces actualiza una variable global

    def visitIdAtom(self, ctx):
            var_name = ctx.ID().getText()
            return self.get_variable(var_name)

    # Instrucción return: lanzar excepción para cortar ejecución y devolver valor
    def visitReturn_stmt(self, ctx):
        value = self.visit(ctx.expr())
        raise ReturnValue(value)


