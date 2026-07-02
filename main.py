from tkinter import *
import tkinter 
from datetime import datetime

import pyglet 
pyglet.font.add_file("Digital-7.ttf")


########## cores ############
cor1 = "#3b3b3b"  # black
cor2 = "#feffff"  # white
cor3 = "#21c6a8"  # green
cor4 ="#eb463b"  # red
cor5 = "#dedcdc"  # gray
cor6 = "#3080f0"  # blue

fundo = cor1
cor = cor2

janela = Tk()
janela.title("")
janela.geometry("490x250")
janela.resizable(width=FALSE, height=FALSE)
janela.configure(bg=fundo)


########## criando funcionalidade ############

def relogio():
    tempo=datetime.now()

    hora = tempo.strftime("%H:%M:%S")
    dia_semana = tempo.strftime("%A")
    dia = tempo.day
    mes = tempo.strftime("%b")
    ano = tempo.strftime("%Y")

    l1.config(text=hora)
    l1.after(200, relogio)
    l2.config(text=dia_semana + "  " + str(dia) + 
              "/" + str(mes) + "/" + str(ano))



l1=Label(janela, text="", font=("Digital-7",100), bg=fundo, fg=cor)
l1.grid(row=0, column=0, sticky="w", padx=5)

l2=Label(janela, text="", font=("Digital-7",23), bg=fundo, fg=cor)
l2.grid(row=1, column=0, sticky="w", padx=5)


relogio()
janela.mainloop()
