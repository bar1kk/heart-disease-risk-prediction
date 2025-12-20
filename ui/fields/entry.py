import tkinter as tk
from tkinter import ttk
from ui.fields.base import BaseField


class EntryField(BaseField):
    def __init__(self, parent):
        self.widget = ttk.Entry(parent)

    def get(self) -> str:
        return self.widget.get()

    def set(self, value: str):
        self.widget.delete(0, tk.END)
        self.widget.insert(0, value)
