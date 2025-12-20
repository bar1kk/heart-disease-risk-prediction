import random
import numpy as np
from domain.feature import Feature, FeatureType

class FeatureValueGenerator:

    def default(self, feature: Feature) -> str:
        if feature.type == FeatureType.BOOL:
            return "False"

        if feature.type == FeatureType.STRING:
            return feature.values[0]

        if feature.type == FeatureType.FLOAT:
            return f"{feature.mean:.1f}"

        return str(int(round(feature.mean)))

    def random(self, feature: Feature) -> str:
        if feature.type == FeatureType.BOOL:
            return random.choice(["True", "False"])

        if feature.type == FeatureType.STRING:
            return random.choice(feature.values)

        std = (feature.max - feature.min) / 6
        val = np.random.normal(feature.mean, std)
        val = np.clip(val, feature.min, feature.max)

        return f"{val:.1f}" if feature.type == FeatureType.FLOAT else str(int(round(val)))
