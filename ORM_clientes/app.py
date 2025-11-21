import customtkinter as ctk
from tkinter import messagebox
from crud import cliente_crud, menu_crud, ingrediente_crud, pedido_crud

ctk.set_appearance_mode('System')
ctk.set_default_color_theme('blue')

class App(ctk.CTk):
    def __init__(self):
        super()