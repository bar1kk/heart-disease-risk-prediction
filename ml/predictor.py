class Predictor:
    def __init__(self, pipeline):
        self.pipeline = pipeline

    def predict(self, df):
        pred = int(self.pipeline.predict(df)[0])
        proba = self.pipeline.predict_proba(df)[0, 1] * 100
        return pred, proba
