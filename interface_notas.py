import tkinter as tk
from tkinter import messagebox
import csv
import os

def calcular_e_salvar():
    try:
        # 1. Coleta os dados
        aluno = entry_aluno.get().strip()
        if not aluno:
            messagebox.showwarning("Atenção", "Digite o nome do aluno!")
            return

        n1 = float(entry_n1.get().replace(',', '.'))
        n2 = float(entry_n2.get().replace(',', '.'))
        n3 = float(entry_n3.get().replace(',', '.'))

        # 2. Lógica da Média
        media = (n1 + n2 + n3) / 3
        
        if media >= 7.0:
            status, cor = "APROVADO", "#27ae60"
        elif 5.0 <= media < 7.0:
            status, cor = "RECUPERAÇÃO", "#f1c40f"
        else:
            status, cor = "REPROVADO", "#e74c3c"

        # 3. Atualiza a Interface
        lbl_resultado.config(text=f"Média: {media:.2f} - {status}", bg=cor, fg="white")

        # 4. SALVAR NO EXCEL (CSV)
        arquivo_existe = os.path.exists('notas_turma.csv')
        
        with open('notas_turma.csv', mode='a', newline='', encoding='utf-8') as f:
            escritor = csv.writer(f)
            # Se o arquivo for novo, cria o cabeçalho
            if not arquivo_existe:
                escritor.writerow(['Aluno', 'Nota 1', 'Nota 2', 'Nota 3', 'Média', 'Status'])
            
            escritor.writerow([aluno, n1, n2, n3, f"{media:.2f}", status])
        
        messagebox.showinfo("Sucesso", f"Dados de {aluno} salvos no diário!")

    except ValueError:
        messagebox.showerror("Erro", "Insira apenas números nas notas!")

# --- Interface Gráfica ---
janela = tk.Tk()
janela.title("MaxNotas v2.0 - Diário de Classe")
janela.geometry("400x500")
janela.configure(bg="#f0f2f5")

tk.Label(janela, text="SISTEMA DE NOTAS", font=("Arial", 16, "bold"), bg="#f0f2f5", fg="#2c3e50").pack(pady=15)

# Campos
def criar_campo(texto):
    tk.Label(janela, text=texto, bg="#f0f2f5", font=("Arial", 10)).pack()
    entry = tk.Entry(janela, font=("Arial", 11), justify='center')
    entry.pack(pady=5, ipady=3)
    return entry

entry_aluno = criar_campo("Nome do Aluno:")
entry_n1 = criar_campo("Nota 1:")
entry_n2 = criar_campo("Nota 2:")
entry_n3 = criar_campo("Nota 3:")

# Botão
btn = tk.Button(janela, text="CALCULAR E SALVAR NO DIÁRIO", command=calcular_e_salvar,
                bg="#3498db", fg="white", font=("Arial", 10, "bold"), cursor="hand2")
btn.pack(pady=20, fill="x", padx=40)

# Resultado
lbl_resultado = tk.Label(janela, text="Resultado aparecerá aqui", font=("Arial", 12, "bold"), pady=15)
lbl_resultado.pack(fill="x")

janela.mainloop()