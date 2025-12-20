import joblib

class ModelLoader:

    @staticmethod
    def load(path: str):
        data = joblib.load(path)
        return data["pipeline"], data["meta"]
