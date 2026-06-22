#Calculadora por tela

import tkinter as tk
#Importa a biblioteca tkinter, que é o kit de 
#ferramentas para criar janelas e botões.

def clicar(valor):
    atual = entrada.get() #armazena o que foi digitado na variavel Atual
    entrada.delete(0, tk.END)
    entrada.insert(0, atual + valor)

def calcular():
    try:
        resultado = eval(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, str(resultado))
    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Erro")

def limpar():
    entrada.delete(0, tk.END)

# Janela principal
janela = tk.Tk()
janela.title("Calculadora")
janela.resizable(False, False)

# Campo de texto
entrada = tk.Entry(janela, font=("Arial", 24), justify="right", bd=10)
entrada.grid(row=0, column=0, columnspan=4)

# Botões
botoes = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
]

for (texto, linha, coluna) in botoes:
    if texto == "C":
        btn = tk.Button(janela, text=texto, font=("Arial", 18), width=5, height=2,
                        command=limpar)
    else:
        btn = tk.Button(janela, text=texto, font=("Arial", 18), width=5, height=2,
                        command=lambda t=texto: clicar(t))
    btn.grid(row=linha, column=coluna)

# Botão de igual
tk.Button(janela, text="=", font=("Arial", 18), width=23, height=2,
          command=calcular).grid(row=5, column=0, columnspan=4)

janela.mainloop()