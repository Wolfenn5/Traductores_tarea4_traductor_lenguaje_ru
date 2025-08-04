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

    def visitPrograma(self, ctx):
        return self.visitChildren(ctx)

    def visitBloque(self, ctx):
        for stmt in ctx.sentencia():
            self.visit(stmt)

    def visitAsignacion(self, ctx):
        var_name = ctx.ID().getText()
        value = self.visit(ctx.expr())
        self.set_variable(var_name, value)
        return value

    def visitImprimir(self, ctx):
        value = self.visit(ctx.expr())
        print(value)
        return value

    def visitAtomExpr(self, ctx):
        return self.visit(ctx.atomo())

    def visitNumberAtom(self, ctx):
        if ctx.INT():
            return int(ctx.INT().getText())
        else:
            return float(ctx.FLOAT().getText())

    def visitIdAtom(self, ctx):
        var_name = ctx.ID().getText()
        return self.memory.get(var_name, 0)

    def visitAditivaExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.op.type == RuParser.MAS:
            return left + right
        else:
            return left - right

    def visitMultiplicacionExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.op.type == RuParser.MULT:
            return left * right
        else:
            return left / right

    def visitStringAtom(self, ctx):
        return ctx.STRING().getText()[1:-1]

    def visitRelacionalExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.op.type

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

    def visitSentencia_while(self, ctx):
        while self.visit(ctx.expr()):
            self.visit(ctx.bloque_de_sentencia())

    def visitBloque_de_sentencia(self, ctx):
        # Si el bloque contiene varias sentencias
        if ctx.bloque():
            return self.visit(ctx.bloque())
        else:
            # Si es solo una sentencia
            return self.visit(ctx.sentencia())

    def visitSentencia_if(self, ctx):
        n = len(ctx.bloque_condicional())
        for i in range(n):
            condicion = self.visit(ctx.bloque_condicional(i).expr())
            if condicion:
                self.visit(ctx.bloque_condicional(i).bloque_de_sentencia())
                return

        if ctx.ELSE():
            self.visit(ctx.bloque_de_sentencia())


    def visitSentencia_for(self, ctx):
        if ctx.asignacion(0) is not None:
            self.visit(ctx.asignacion(0))

        while self.visit(ctx.expr()):
            self.visit(ctx.bloque_de_sentencia())

            if ctx.asignacion(1) is not None:
                self.visit(ctx.asignacion(1))


 # Declarar función: guardar AST del bloque y parámetros
    def visitFuncion(self, ctx):
        func_name = ctx.ID().getText()
        params = []
        if ctx.parametros():
            params = [p.getText() for p in ctx.parametros().parametro()]
        self.functions[func_name] = {
            'params': params,
            'block': ctx.bloque_de_sentencia(),
        }
        return None

    # Llamar función
    def visitLlamada_funcion(self, ctx):
        func_name = ctx.ID().getText()
        func = self.functions.get(func_name)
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
        if self.call_stack:
            local_vars = self.call_stack[-1]
            if name in local_vars:
                return local_vars[name]
        return self.memory.get(name, 0)

    def set_variable(self, name, value):
        if self.call_stack:
            local_vars = self.call_stack[-1]
            if name in local_vars:
                local_vars[name] = value
                return
        self.memory[name] = value

    def visitIdAtom(self, ctx):
            var_name = ctx.ID().getText()
            return self.get_variable(var_name)

    # Instrucción return: lanzar excepción para cortar ejecución y devolver valor
    def visitReturn_stmt(self, ctx):
        value = self.visit(ctx.expr())
        raise ReturnValue(value)


