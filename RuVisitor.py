# Generated from Ru.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .RuParser import RuParser
else:
    from RuParser import RuParser

# This class defines a complete generic visitor for a parse tree produced by RuParser.

class RuVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by RuParser#programa.
    def visitPrograma(self, ctx:RuParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#bloque.
    def visitBloque(self, ctx:RuParser.BloqueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#sentencia.
    def visitSentencia(self, ctx:RuParser.SentenciaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#asignacion.
    def visitAsignacion(self, ctx:RuParser.AsignacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#sentencia_if.
    def visitSentencia_if(self, ctx:RuParser.Sentencia_ifContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#bloque_condicional.
    def visitBloque_condicional(self, ctx:RuParser.Bloque_condicionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#bloque_de_sentencia.
    def visitBloque_de_sentencia(self, ctx:RuParser.Bloque_de_sentenciaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#sentencia_while.
    def visitSentencia_while(self, ctx:RuParser.Sentencia_whileContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#sentencia_for.
    def visitSentencia_for(self, ctx:RuParser.Sentencia_forContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#funcion.
    def visitFuncion(self, ctx:RuParser.FuncionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#parametros.
    def visitParametros(self, ctx:RuParser.ParametrosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#parametro.
    def visitParametro(self, ctx:RuParser.ParametroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#llamada_funcion.
    def visitLlamada_funcion(self, ctx:RuParser.Llamada_funcionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#argumentos.
    def visitArgumentos(self, ctx:RuParser.ArgumentosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#return_stmt.
    def visitReturn_stmt(self, ctx:RuParser.Return_stmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#tipo.
    def visitTipo(self, ctx:RuParser.TipoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#log.
    def visitLog(self, ctx:RuParser.LogContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#imprimir.
    def visitImprimir(self, ctx:RuParser.ImprimirContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#MenosUnarioExpr.
    def visitMenosUnarioExpr(self, ctx:RuParser.MenosUnarioExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#notExpr.
    def visitNotExpr(self, ctx:RuParser.NotExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#multiplicacionExpr.
    def visitMultiplicacionExpr(self, ctx:RuParser.MultiplicacionExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#atomExpr.
    def visitAtomExpr(self, ctx:RuParser.AtomExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#orExpr.
    def visitOrExpr(self, ctx:RuParser.OrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#callFunExpr.
    def visitCallFunExpr(self, ctx:RuParser.CallFunExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#powExpr.
    def visitPowExpr(self, ctx:RuParser.PowExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#igualdadExpr.
    def visitIgualdadExpr(self, ctx:RuParser.IgualdadExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#relacionalExpr.
    def visitRelacionalExpr(self, ctx:RuParser.RelacionalExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#aditivaExpr.
    def visitAditivaExpr(self, ctx:RuParser.AditivaExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#andExpr.
    def visitAndExpr(self, ctx:RuParser.AndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#parExpr.
    def visitParExpr(self, ctx:RuParser.ParExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#numberAtom.
    def visitNumberAtom(self, ctx:RuParser.NumberAtomContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#booleanAtom.
    def visitBooleanAtom(self, ctx:RuParser.BooleanAtomContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#idAtom.
    def visitIdAtom(self, ctx:RuParser.IdAtomContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#stringAtom.
    def visitStringAtom(self, ctx:RuParser.StringAtomContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RuParser#nilAtom.
    def visitNilAtom(self, ctx:RuParser.NilAtomContext):
        return self.visitChildren(ctx)



del RuParser