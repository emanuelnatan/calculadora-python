import tkinter as tk
from tkinter import messagebox
import math

class Calculadora:
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Calculadora Avançada")
        self.janela.geometry("400x620")
        self.janela.minsize(360, 560)
        self.janela.configure(bg="#1e1e2f")

        self.expressao = ""
        self.memoria = 0
        self.historico = []
        self.tema_escuro = True  # começa no tema escuro

        self.criar_interface()
        self.aplicar_tema()

        # Atalhos do teclado
        self.janela.bind("<Key>", self.tecla_pressionada)

    def criar_interface(self):
        # === Barra superior com botão de tema ===
        self.frame_topo = tk.Frame(self.janela, bg="#1e1e2f")
        self.frame_topo.grid(row=0, column=0, columnspan=5, sticky="ew", padx=12, pady=(12, 5))

        self.btn_tema = tk.Button(
            self.frame_topo, text="☀️", font=("Arial", 14),
            bg="#3a3a4c", fg="white", bd=0, width=3,
            command=self.alternar_tema
        )
        self.btn_tema.pack(side="right")

        # === Display ===
        self.display_var = tk.StringVar()
        self.display = tk.Entry(
            self.janela,
            textvariable=self.display_var,
            font=("Arial", 28),
            justify="right",
            bd=0,
            relief="flat",
            readonlybackground="#0f0f1a",
            state="readonly"
        )
        self.display.grid(row=1, column=0, columnspan=5, padx=12, pady=15, ipadx=10, ipady=30, sticky="ew")

        # === Frame dos botões ===
        self.frame_botoes = tk.Frame(self.janela, bg="#1e1e2f")
        self.frame_botoes.grid(row=2, column=0, columnspan=5, padx=10, pady=10, sticky="nsew")

        botoes = [
            ('MC', 0, 0), ('MR', 0, 1), ('M+', 0, 2), ('M-', 0, 3), ('⌫', 0, 4),
            ('√', 1, 0), ('x²', 1, 1), ('xʸ', 1, 2), ('%', 1, 3), ('÷', 1, 4),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('×', 2, 3), 
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('−', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
            ('±', 5, 0), ('0', 5, 1), ('.', 5, 2), ('=', 5, 3),
            ('Histórico', 6, 0, 5)
        ]

        for btn in botoes:
            texto = btn[0]
            row = btn[1]
            col = btn[2]
            colspan = btn[3] if len(btn) > 3 else 1

            if texto == '=':
                comando = self.calcular
            elif texto == 'C':
                comando = self.limpar
            elif texto == '⌫':
                comando = self.backspace
            elif texto == 'Histórico':
                comando = self.mostrar_historico
            elif texto in ('MC', 'MR', 'M+', 'M-', '√', 'x²', 'xʸ', '%', '±'):
                comando = lambda t=texto: self.funcao_especial(t)
            else:
                comando = lambda t=texto: self.adicionar(t)

            cor_bg = "#ff3b30" if texto == 'C' else \
                     "#34c759" if texto == '=' else \
                     "#007aff" if texto == 'Histórico' else \
                     "#ff9500" if texto in ('MC','MR','M+','M-','√','x²','xʸ','%','±','⌫') else "#3a3a4c"

            botao = tk.Button(
                self.frame_botoes,
                text=texto,
                font=("Arial", 17 if texto != "Histórico" else 14),
                bg=cor_bg,
                fg="white",
                bd=0,
                command=comando
            )
            botao.grid(row=row, column=col, columnspan=colspan,
                       padx=6, pady=6, ipadx=8, ipady=22, sticky="nsew")

        # Configuração de redimensionamento
        self.janela.grid_rowconfigure(2, weight=1)
        self.janela.grid_columnconfigure(0, weight=1)
        for i in range(5):
            self.frame_botoes.grid_columnconfigure(i, weight=1)
        for i in range(7):
            self.frame_botoes.grid_rowconfigure(i, weight=1)

    def aplicar_tema(self):
        if self.tema_escuro:
            bg_janela = "#1e1e2f"
            bg_display = "#0f0f1a"
            fg_display = "#ffffff"
            bg_frame = "#1e1e2f"
        else:
            bg_janela = "#f0f0f5"
            bg_display = "#ffffff"
            fg_display = "#1e1e2f"
            bg_frame = "#f0f0f5"

        self.janela.configure(bg=bg_janela)
        self.frame_topo.configure(bg=bg_janela)
        self.frame_botoes.configure(bg=bg_frame)
        self.display.configure(bg=bg_display, fg=fg_display, readonlybackground=bg_display)

        # Atualiza cor do botão de tema
        self.btn_tema.configure(text="☀️" if self.tema_escuro else "🌙")

    def alternar_tema(self):
        self.tema_escuro = not self.tema_escuro
        self.aplicar_tema()

    def adicionar(self, valor):
        if valor == '÷': valor = '/'
        elif valor == '×': valor = '*'
        elif valor == '−': valor = '-'
        self.expressao += str(valor)
        self.display_var.set(self.expressao)

    def backspace(self):
        self.expressao = self.expressao[:-1]
        self.display_var.set(self.expressao)

    def calcular(self):
        try:
            expr = self.expressao.replace('%', '/100')
            resultado = eval(expr)
            
            if isinstance(resultado, float) and resultado.is_integer():
                resultado = int(resultado)

            self.historico.append(f"{self.expressao} = {resultado}")
            if len(self.historico) > 10:
                self.historico.pop(0)

            self.expressao = str(resultado)
            self.display_var.set(self.expressao)

        except ZeroDivisionError:
            messagebox.showerror("Erro", "Não é possível dividir por zero!")
            self.limpar()
        except:
            messagebox.showerror("Erro", "Expressão inválida!")
            self.limpar()

    def funcao_especial(self, op):
        try:
            if not self.expressao and op not in ('MC', 'MR', 'M+', 'M-'):
                return

            if op == '√':
                valor = float(self.display_var.get() or 0)
                if valor < 0:
                    raise ValueError("Raiz de número negativo")
                resultado = math.sqrt(valor)
                self.expressao = str(resultado)
                self.display_var.set(self.expressao)

            elif op == 'x²':
                valor = float(self.display_var.get() or 0)
                resultado = valor ** 2
                self.expressao = str(resultado)
                self.display_var.set(self.expressao)

            elif op == 'xʸ':
                self.expressao += "**"
                self.display_var.set(self.expressao)

            elif op == '%':
                self.expressao += "%"
                self.display_var.set(self.expressao)

            elif op == '±':
                if self.expressao and self.expressao != "0":
                    self.expressao = '-' + self.expressao if not self.expressao.startswith('-') else self.expressao[1:]
                    self.display_var.set(self.expressao)

            elif op == 'MC':
                self.memoria = 0
            elif op == 'MR':
                self.expressao = str(self.memoria)
                self.display_var.set(self.expressao)
            elif op == 'M+':
                self.memoria += float(self.display_var.get() or 0)
            elif op == 'M-':
                self.memoria -= float(self.display_var.get() or 0)

        except Exception as e:
            messagebox.showerror("Erro", "Operação inválida!")
            self.limpar()

    def limpar(self):
        self.expressao = ""
        self.display_var.set("")

    def mostrar_historico(self):
        if not self.historico:
            messagebox.showinfo("Histórico", "Nenhum cálculo realizado ainda.")
            return
        hist_str = "\n".join(self.historico[-10:])
        messagebox.showinfo("Histórico de Cálculos", hist_str)

    def tecla_pressionada(self, evento):
        tecla = evento.char
        if tecla in "0123456789.+-*/":
            if tecla == "*": self.adicionar("×")
            elif tecla == "/": self.adicionar("÷")
            elif tecla == "-": self.adicionar("−")
            else: self.adicionar(tecla)
        elif tecla == "\r" or tecla == "=":
            self.calcular()
        elif tecla == "\x08":           # Backspace
            self.backspace()
        elif tecla.lower() == "c":
            self.limpar()

    def iniciar(self):
        self.janela.mainloop()


# ===================== EXECUTAR =====================
if __name__ == "__main__":
    calc = Calculadora()
    calc.iniciar()