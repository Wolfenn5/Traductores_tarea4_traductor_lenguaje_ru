# antlr -Dlanguage=Python3 -visitor Ru.g4

import tkinter as tk
from tkinter import filedialog, messagebox
import sys
import os
from antlr4 import *
from RuLexer import RuLexer
from RuParser import RuParser
from MyVisitor import MyVisitor


# Clase para redirigir la stdout a tkinter
class RedirectText(object):
    def __init__(self, text_ctrl):
        self.output = text_ctrl

    def write(self, string):
        self.output.insert(tk.END, string)
        self.output.see(tk.END)

    def flush(self):
        pass


# Funcion que ejecuta el codigo ru
def run_code(input_code):
    input_stream = InputStream(input_code)
    lexer = RuLexer(input_stream) # pasa por el lexer para obtener los tokens
    stream = CommonTokenStream(lexer) # crea el flujo de tokens
    parser = RuParser(stream) # "parsea" el flujo de los tokens para obtener el arbol
    tree = parser.programa()
    visitor = MyVisitor()
    result = visitor.visit(tree) # genera el arbol
    return result

def open_file():
    file_path = filedialog.askopenfilename(filetypes=[("Archivo Ru", "*.ru"), ("Todos", "*.*")])
    if file_path:
        with open(file_path, 'r', encoding='utf-8') as file:
            code_input.delete("1.0", tk.END)
            code_input.insert(tk.END, file.read())

def save_output():
    file_path = filedialog.asksaveasfilename(defaultextension=".ru", filetypes=[("Archivo Ru", "*.ru"), ("Todos los archivos", "*.*")])
    if file_path:
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(output_box.get("1.0", tk.END))
            #file.write(code_input.get("1.0", tk.END))
            

def execute():
    output_box.delete("1.0", tk.END) # ejecuta lo que este en "la box" de entrada, 1 para indicar primera linea del texto
    try:
        code = code_input.get("1.0", tk.END)
        run_code(code)
    except Exception as e:
        messagebox.showerror("Error", str(e))



root = tk.Tk()
root.title("Traductor Ru")

frame = tk.Frame(root)
frame.pack(padx=10, pady=10)

tk.Label(frame, text="Código Ru:").pack(anchor="w")
code_input = tk.Text(frame, height=15, width=80)
code_input.pack()

button_frame = tk.Frame(frame)
button_frame.pack(pady=5)

tk.Button(button_frame, text="Cargar archivo", command=open_file).pack(side=tk.LEFT, padx=5)
tk.Button(button_frame, text="Ejecutar", command=execute).pack(side=tk.LEFT, padx=5)
tk.Button(button_frame, text="Guardar salida", command=save_output).pack(side=tk.LEFT, padx=5)

tk.Label(frame, text="Salida:").pack(anchor="w")
output_box = tk.Text(frame, height=10, width=80)
output_box.pack()

sys.stdout = RedirectText(output_box)
sys.stderr = RedirectText(output_box)

root.mainloop()