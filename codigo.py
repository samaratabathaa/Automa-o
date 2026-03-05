# Para instalar algo basta inserir (pip install) antes do pacote. 

import pyautogui
import pandas
import time

# pyautogui.click -> Clica
# pyautogui.press -> Aperta uma tecla
# pyautogui.write -> escreve um texto
# pyautogui.hotkey -> Aperta um atalho

# Passo a passo do programa
# Passo 1: Entrar no sistema da Empresa

pyautogui.PAUSE = 0.5
link = ("https://dlp.hashtagtreinamentos.com/python/intensivao/login")

pyautogui.press("win")
pyautogui.write("edge")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")

# Passo 2: Fazer login
time.sleep(3)

pyautogui.click(x=1097, y=505)
pyautogui.write("samaratabatha7@gmail.com")
pyautogui.hotkey("tab")
pyautogui.write("senhateste")
pyautogui.hotkey("tab")
pyautogui.hotkey("enter")

time.sleep(4)
# Passo 3: Abrir a base de dados

tabela = pandas.read_csv("produtos.csv")
print(tabela)

# Passo 4: Cadastrar 1 produto

for linha in tabela.index:

    pyautogui.click(x=666, y=360)
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write("obs")
    pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.scroll(5000)


# Passo 5: Repetir o passo 4 até acabar a lista.

str(3)



