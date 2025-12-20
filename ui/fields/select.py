from tkinter import ttk
from ui.fields.base import BaseField


class SelectField(BaseField):
    def __init__(self, parent, values: list[str]):
        self.widget = ttk.Combobox(
            parent,
            values=values,
            state="readonly"
        )
        self.widget.set("")

    def get(self) -> str:
        return self.widget.get()

    def set(self, value: str):
        self.widget.set(value)
