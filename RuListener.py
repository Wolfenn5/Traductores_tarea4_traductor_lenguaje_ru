# Generated from Ru.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .RuParser import RuParser
else:
    from RuParser import RuParser

# This class defines a complete listener for a parse tree produced by RuParser.
class RuListener(ParseTreeListener):

    # Enter a parse tree produced by RuParser#programa.
    def enterPrograma(self, ctx:RuParser.ProgramaContext):
        pass

    # Exit a parse tree produced by RuParser#programa.
    def exitPrograma(self, ctx:RuParser.ProgramaContext):
        pass


    # Enter a parse tree produced by RuParser#bloque.
    def enterBloque(self, ctx:RuParser.BloqueContext):
        pass

    # Exit a parse tree produced by RuParser#bloque.
    def exitBloque(self, ctx:RuParser.BloqueContext):
        pass


    # Enter a parse tree produced by RuParser#sentencia.
    def enterSentencia(self, ctx:RuParser.SentenciaContext):
        pass

    # Exit a parse tree produced by RuParser#sentencia.
    def exitSentencia(self, ctx:RuParser.SentenciaContext):
        pass


    # Enter a parse tree produced by RuParser#asignacion.
    def enterAsignacion(self, ctx:RuParser.AsignacionContext):
        pass

    # Exit a parse tree produced by RuParser#asignacion.
    def exitAsignacion(self, ctx:RuParser.AsignacionContext):
        pass


    # Enter a parse tree produced by RuParser#sentencia_if.
    def enterSentencia_if(self, ctx:RuParser.Sentencia_ifContext):
        pass

    # Exit a parse tree produced by RuParser#sentencia_if.
    def exitSentencia_if(self, ctx:RuParser.Sentencia_ifContext):
        pass


    # Enter a parse tree produced by RuParser#bloque_condicional.
    def enterBloque_condicional(self, ctx:RuParser.Bloque_condicionalContext):
        pass

    # Exit a parse tree produced by RuParser#bloque_condicional.
    def exitBloque_condicional(self, ctx:RuParser.Bloque_condicionalContext):
        pass


    # Enter a parse tree produced by RuParser#bloque_de_sentencia.
    def enterBloque_de_sentencia(self, ctx:RuParser.Bloque_de_sentenciaContext):
        pass

    # Exit a parse tree produced by RuParser#bloque_de_sentencia.
    def exitBloque_de_sentencia(self, ctx:RuParser.Bloque_de_sentenciaContext):
        pass


    # Enter a parse tree produced by RuParser#sentencia_while.
    def enterSentencia_while(self, ctx:RuParser.Sentencia_whileContext):
        pass

    # Exit a parse tree produced by RuParser#sentencia_while.
    def exitSentencia_while(self, ctx:RuParser.Sentencia_whileContext):
        pass


    # Enter a parse tree produced by RuParser#sentencia_for.
    def enterSentencia_for(self, ctx:RuParser.Sentencia_forContext):
        pass

    # Exit a parse tree produced by RuParser#sentencia_for.
    def exitSentencia_for(self, ctx:RuParser.Sentencia_forContext):
        pass


    # Enter a parse tree produced by RuParser#funcion.
    def enterFuncion(self, ctx:RuParser.FuncionContext):
        pass

    # Exit a parse tree produced by RuParser#funcion.
    def exitFuncion(self, ctx:RuParser.FuncionContext):
        pass


    # Enter a parse tree produced by RuParser#parametros.
    def enterParametros(self, ctx:RuParser.ParametrosContext):
        pass

    # Exit a parse tree produced by RuParser#parametros.
    def exitParametros(self, ctx:RuParser.ParametrosContext):
        pass


    # Enter a parse tree produced by RuParser#parametro.
    def enterParametro(self, ctx:RuParser.ParametroContext):
        pass

    # Exit a parse tree produced by RuParser#parametro.
    def exitParametro(self, ctx:RuParser.ParametroContext):
        pass


    # Enter a parse tree produced by RuParser#llamada_funcion.
    def enterLlamada_funcion(self, ctx:RuParser.Llamada_funcionContext):
        pass

    # Exit a parse tree produced by RuParser#llamada_funcion.
    def exitLlamada_funcion(self, ctx:RuParser.Llamada_funcionContext):
        pass


    # Enter a parse tree produced by RuParser#argumentos.
    def enterArgumentos(self, ctx:RuParser.ArgumentosContext):
        pass

    # Exit a parse tree produced by RuParser#argumentos.
    def exitArgumentos(self, ctx:RuParser.ArgumentosContext):
        pass


    # Enter a parse tree produced by RuParser#return_stmt.
    def enterReturn_stmt(self, ctx:RuParser.Return_stmtContext):
        pass

    # Exit a parse tree produced by RuParser#return_stmt.
    def exitReturn_stmt(self, ctx:RuParser.Return_stmtContext):
        pass


    # Enter a parse tree produced by RuParser#tipo.
    def enterTipo(self, ctx:RuParser.TipoContext):
        pass

    # Exit a parse tree produced by RuParser#tipo.
    def exitTipo(self, ctx:RuParser.TipoContext):
        pass


    # Enter a parse tree produced by RuParser#log.
    def enterLog(self, ctx:RuParser.LogContext):
        pass

    # Exit a parse tree produced by RuParser#log.
    def exitLog(self, ctx:RuParser.LogContext):
        pass


    # Enter a parse tree produced by RuParser#imprimir.
    def enterImprimir(self, ctx:RuParser.ImprimirContext):
        pass

    # Exit a parse tree produced by RuParser#imprimir.
    def exitImprimir(self, ctx:RuParser.ImprimirContext):
        pass


    # Enter a parse tree produced by RuParser#MenosUnarioExpr.
    def enterMenosUnarioExpr(self, ctx:RuParser.MenosUnarioExprContext):
        pass

    # Exit a parse tree produced by RuParser#MenosUnarioExpr.
    def exitMenosUnarioExpr(self, ctx:RuParser.MenosUnarioExprContext):
        pass


    # Enter a parse tree produced by RuParser#notExpr.
    def enterNotExpr(self, ctx:RuParser.NotExprContext):
        pass

    # Exit a parse tree produced by RuParser#notExpr.
    def exitNotExpr(self, ctx:RuParser.NotExprContext):
        pass


    # Enter a parse tree produced by RuParser#multiplicacionExpr.
    def enterMultiplicacionExpr(self, ctx:RuParser.MultiplicacionExprContext):
        pass

    # Exit a parse tree produced by RuParser#multiplicacionExpr.
    def exitMultiplicacionExpr(self, ctx:RuParser.MultiplicacionExprContext):
        pass


    # Enter a parse tree produced by RuParser#atomExpr.
    def enterAtomExpr(self, ctx:RuParser.AtomExprContext):
        pass

    # Exit a parse tree produced by RuParser#atomExpr.
    def exitAtomExpr(self, ctx:RuParser.AtomExprContext):
        pass


    # Enter a parse tree produced by RuParser#orExpr.
    def enterOrExpr(self, ctx:RuParser.OrExprContext):
        pass

    # Exit a parse tree produced by RuParser#orExpr.
    def exitOrExpr(self, ctx:RuParser.OrExprContext):
        pass


    # Enter a parse tree produced by RuParser#callFunExpr.
    def enterCallFunExpr(self, ctx:RuParser.CallFunExprContext):
        pass

    # Exit a parse tree produced by RuParser#callFunExpr.
    def exitCallFunExpr(self, ctx:RuParser.CallFunExprContext):
        pass


    # Enter a parse tree produced by RuParser#powExpr.
    def enterPowExpr(self, ctx:RuParser.PowExprContext):
        pass

    # Exit a parse tree produced by RuParser#powExpr.
    def exitPowExpr(self, ctx:RuParser.PowExprContext):
        pass


    # Enter a parse tree produced by RuParser#igualdadExpr.
    def enterIgualdadExpr(self, ctx:RuParser.IgualdadExprContext):
        pass

    # Exit a parse tree produced by RuParser#igualdadExpr.
    def exitIgualdadExpr(self, ctx:RuParser.IgualdadExprContext):
        pass


    # Enter a parse tree produced by RuParser#relacionalExpr.
    def enterRelacionalExpr(self, ctx:RuParser.RelacionalExprContext):
        pass

    # Exit a parse tree produced by RuParser#relacionalExpr.
    def exitRelacionalExpr(self, ctx:RuParser.RelacionalExprContext):
        pass


    # Enter a parse tree produced by RuParser#aditivaExpr.
    def enterAditivaExpr(self, ctx:RuParser.AditivaExprContext):
        pass

    # Exit a parse tree produced by RuParser#aditivaExpr.
    def exitAditivaExpr(self, ctx:RuParser.AditivaExprContext):
        pass


    # Enter a parse tree produced by RuParser#andExpr.
    def enterAndExpr(self, ctx:RuParser.AndExprContext):
        pass

    # Exit a parse tree produced by RuParser#andExpr.
    def exitAndExpr(self, ctx:RuParser.AndExprContext):
        pass


    # Enter a parse tree produced by RuParser#parExpr.
    def enterParExpr(self, ctx:RuParser.ParExprContext):
        pass

    # Exit a parse tree produced by RuParser#parExpr.
    def exitParExpr(self, ctx:RuParser.ParExprContext):
        pass


    # Enter a parse tree produced by RuParser#numberAtom.
    def enterNumberAtom(self, ctx:RuParser.NumberAtomContext):
        pass

    # Exit a parse tree produced by RuParser#numberAtom.
    def exitNumberAtom(self, ctx:RuParser.NumberAtomContext):
        pass


    # Enter a parse tree produced by RuParser#booleanAtom.
    def enterBooleanAtom(self, ctx:RuParser.BooleanAtomContext):
        pass

    # Exit a parse tree produced by RuParser#booleanAtom.
    def exitBooleanAtom(self, ctx:RuParser.BooleanAtomContext):
        pass


    # Enter a parse tree produced by RuParser#idAtom.
    def enterIdAtom(self, ctx:RuParser.IdAtomContext):
        pass

    # Exit a parse tree produced by RuParser#idAtom.
    def exitIdAtom(self, ctx:RuParser.IdAtomContext):
        pass


    # Enter a parse tree produced by RuParser#stringAtom.
    def enterStringAtom(self, ctx:RuParser.StringAtomContext):
        pass

    # Exit a parse tree produced by RuParser#stringAtom.
    def exitStringAtom(self, ctx:RuParser.StringAtomContext):
        pass


    # Enter a parse tree produced by RuParser#nilAtom.
    def enterNilAtom(self, ctx:RuParser.NilAtomContext):
        pass

    # Exit a parse tree produced by RuParser#nilAtom.
    def exitNilAtom(self, ctx:RuParser.NilAtomContext):
        pass



del RuParser