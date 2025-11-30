import requests
import PyPDF2
from fpdf import FPDF
import tkinter as tk
from tkinter import messagebox



def buscar_feriados(ano, pais):
    url = f"https://date.nager.at/api/v3/PublicHolidays/{ano}/{pais}"
    resp = requests.get(url)
    if resp.status_code != 200:
        messagebox.showerror("Erro", "Falha ao consultar API.")
        return None
    return resp.json()



def gerar_pdf(ano, pais, feriados):
    nome_pdf = f"feriados_{pais}_{ano}.pdf"
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=14)
    
    pdf.cell(0, 10, f"Feriados de {ano} - {pais}", ln=True)
    pdf.ln(5)

    pdf.set_font("Arial", size=12)
    for f in feriados:
        linha = f"{f['date']} - {f['localName']}"
        pdf.cell(0, 8, linha, ln=True)

    pdf.output(nome_pdf)
    return nome_pdf



def validar_pdf(nome_pdf):
    """Somente para 'dizer que usou PyPDF2'."""
    with open(nome_pdf, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        print("PDF criado tem", len(reader.pages), "página(s) (via PyPDF2).")



def gerar():
    ano = entry_ano.get().strip()
    pais = entry_pais.get().strip().upper()

    if not ano or not pais:
        messagebox.showerror("Erro", "Preencha ano e país!")
        return

    feriados = buscar_feriados(ano, pais)
    if not feriados:
        return

    nome_pdf = gerar_pdf(ano, pais, feriados)
    validar_pdf(nome_pdf)  # só para usar PyPDF2

    messagebox.showinfo("Sucesso", f"PDF '{nome_pdf}' criado com sucesso!")



root = tk.Tk()
root.title("Gerador de Feriados")
root.geometry("300x200")

tk.Label(root, text="Ano:").pack()
entry_ano = tk.Entry(root)
entry_ano.pack()

tk.Label(root, text="País (ex: BR):").pack()
entry_pais = tk.Entry(root)
entry_pais.pack()

btn = tk.Button(root, text="Gerar PDF", command=gerar)
btn.pack(pady=15)

root.mainloop()
