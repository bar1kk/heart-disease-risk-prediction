import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd

from config.meta import MetaConfig
from domain.feature import FeatureType
from domain.generator import FeatureValueGenerator
from domain.input_parser import InputParser, InputValidationError
from ml.model_loader import ModelLoader
from ml.predictor import Predictor

from ui.fields import EntryField, SelectField, BaseField

ACCENT = "#2563eb"
BG = "#f8fafc"
TEXT = "#0f172a"


class CVDPredictorApp:

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Прогнозування ризику ССЗ")
        self.root.geometry("900x650")
        self.root.configure(bg=BG)

        pipeline, meta_raw = ModelLoader.load("model/best_model.joblib")

        self.meta = MetaConfig(meta_raw)
        self.features = self.meta.features

        self.generator = FeatureValueGenerator()
        self.parser = InputParser()
        self.predictor = Predictor(pipeline)

        self.fields: dict[str, BaseField] = {}
        self._build_ui()

    def _build_ui(self):
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)

        sidebar = tk.Frame(self.root, bg=ACCENT, width=260)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="Ризик ССЗ",
            font=("Segoe UI", 20, "bold"),
            fg="white",
            bg=ACCENT
        ).pack(anchor="w", padx=20, pady=(25, 10))

        tk.Label(
            sidebar,
            text=f"Модель: {self.meta.best_model_name}",
            fg="white",
            bg=ACCENT,
            font=("Segoe UI", 14)
        ).pack(anchor="w", padx=20)

        tk.Label(
            sidebar,
            text=self._format_metrics(),
            fg="#dbeafe",
            bg=ACCENT,
            wraplength=220,
            justify="left",
            font=("Segoe UI", 12)
        ).pack(anchor="w", padx=20, pady=(8, 20))

        ttk.Button(sidebar, text="Прогнозувати", command=self.predict).pack(fill="x", padx=20, pady=(0, 10))
        ttk.Button(sidebar, text="Заповнити", command=self.autofill).pack(fill="x", padx=20, pady=(0, 10))
        ttk.Button(sidebar, text="Згенерувати", command=self.generate).pack(fill="x", padx=20, pady=(0, 10))
        ttk.Button(sidebar, text="Очистити", command=self.clear).pack(fill="x", padx=20)

        content = tk.Frame(self.root, bg=BG)
        content.grid(row=0, column=1, sticky="nsew", padx=30, pady=30)
        content.columnconfigure(1, weight=1)

        tk.Label(
            content,
            text="Клінічні дані пацієнта",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 18, "bold")
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 20))

        for i, feature in enumerate(self.features, start=1):
            tk.Label(
                content,
                text=feature.label,
                bg=BG,
                fg=TEXT,
                font=("Segoe UI", 10)
            ).grid(row=i, column=0, sticky="w", pady=6)

            field = self._create_field(content, feature)
            field.widget.grid(row=i, column=1, sticky="ew", pady=6)
            self.fields[feature.name] = field

        self.result = tk.Label(
            content,
            text="",
            bg=BG,
            font=("Segoe UI", 18, "bold")
        )
        self.result.grid(row=len(self.features) + 1, column=0, columnspan=2, pady=30)


    def _create_field(self, parent, feature) -> BaseField:
        if feature.type in {FeatureType.STRING, FeatureType.BOOL}:
            values = (
                feature.values
                if feature.type == FeatureType.STRING
                else ["True", "False"]
            )
            return SelectField(parent, values)

        return EntryField(parent)

    def _format_metrics(self) -> str:
        model_metrics = self.meta.best_model_metrics

        parts = []
        for m in ["Accuracy", "Precision", "Recall", "F1", "AUC_ROC"]:
            parts.append(f"{m}: {model_metrics[m]:.3f}")

        return "\n".join(parts)


    def clear(self):
        for field in self.fields.values():
            field.clear()
        self.result.config(text="")

    def autofill(self):
        for f in self.features:
            field = self.fields[f.name]
            if field.get().strip():
                continue
            field.set(self.generator.default(f))

    def generate(self):
        for f in self.features:
            self.fields[f.name].set(self.generator.random(f))

    def predict(self):
        try:
            data = {}
            for f in self.features:
                raw = self.fields[f.name].get().strip()
                data[f.name] = self.parser.parse(f, raw)

            df = pd.DataFrame([data])
            pred, proba = self.predictor.predict(df)

            if pred == 1:
                self.result.config(text=f"Ризик ССЗ: ВИСОКИЙ ({proba:.1f}%)", fg="#e74c3c")
            else:
                self.result.config(text=f"Ризик ССЗ: НИЗЬКИЙ ({100 - proba:.1f}%)", fg="#27ae60")

        except InputValidationError as e:
            messagebox.showwarning("Помилка", str(e))

def main():
    root = tk.Tk()
    CVDPredictorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
