# ==============================
# BILHETERIA DO CINE PYTHON
# PARTE 1: SEU CÓDIGO (complete as lacunas)
# ==============================

# Mostrando o título do programa
print("=== Bilheteria do Cine Python ===")

# Recebendo os dados do cliente
nome = input("Nome do cliente: ")
filme = input("Filme escolhido: ")
idade = int(input("Idade do cliente: "))
quantidade = int(input("Quantidade de ingressos: "))
preco_inteira = float(input("Preço da inteira (R$): "))

# Menores de 18 anos pagam meia-entrada
if idade < 18:
    preco = preco_inteira / 2
    categoria = "Meia-entrada"
else:
    preco = preco_inteira
    categoria = "Inteira"

# Valor total da compra
total = preco * quantidade

# Quem compra 4 ingressos ou mais ganha pipoca
if quantidade >= 4:
    brinde = "Parabéns! Você ganhou uma pipoca grande."
else:
    brinde = "Bom filme!"

# Mostrando o resumo no terminal
print("Cliente:", nome)
print("Categoria:", categoria)
print("Total a pagar: R$", round(total, 2))
print(brinde)

# ==============================
# PARTE 2: PRONTA (NÃO PRECISA EDITAR)
# Coloca os dados no HTML e abre o ingresso
# ==============================
import os
import webbrowser
from pathlib import Path

pasta = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(pasta, "index.html"), encoding="utf-8") as arquivo:
    pagina = arquivo.read()

pagina = pagina.replace("{{NOME}}", nome)
pagina = pagina.replace("{{FILME}}", filme)
pagina = pagina.replace("{{IDADE}}", str(idade))
pagina = pagina.replace("{{QUANTIDADE}}", str(quantidade))
pagina = pagina.replace("{{CATEGORIA}}", categoria)
pagina = pagina.replace("{{PRECO}}", f"{preco:.2f}".replace(".", ","))
pagina = pagina.replace("{{TOTAL}}", f"{total:.2f}".replace(".", ","))
pagina = pagina.replace("{{BRINDE}}", brinde)

ingresso = os.path.join(pasta, "ingresso.html")

with open(ingresso, "w", encoding="utf-8") as arquivo:
    arquivo.write(pagina)

print("Ingresso gerado! Abrindo no navegador...")
webbrowser.open(Path(ingresso).as_uri())
