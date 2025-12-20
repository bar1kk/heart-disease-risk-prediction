from domain.feature import Feature, FeatureType


LABELS = {
    "age": "Вік",
    "sex": "Стать",
    "cp": "Тип болю в грудях",
    "trestbps": "АТ у спокої (мм рт.ст.)",
    "chol": "Холестерин (мг/дл)",
    "fbs": "Цукор в крові > 120 мг/дл",
    "restecg": "ЕКГ у спокої",
    "thalch": "Максимальна ЧСС (уд/хв)",
    "exang": "Стенокардія при навантаженні",
    "oldpeak": "Депресія ST",
    "slope": "Нахил ST сегмента",
    "ca": "Кількість великих судин",
    "thal": "Таласемія"
}

class MetaConfig:

    def __init__(self, meta: dict):
        self.features = [
            Feature(
                name=f["name"],
                type=FeatureType(f["type"]),
                label=LABELS.get(f["name"], f["name"]),
                min=f.get("min"),
                max=f.get("max"),
                mean=f.get("mean"),
                values=f.get("values")
            )
            for f in meta["features"]
        ]

        self.best_model_name = meta.get("best_model_name")
        self.best_model_metrics = meta.get("best_model_metrics", {})
