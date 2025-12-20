from domain.feature import FeatureType

class InputValidationError(Exception):
    pass

class InputParser:

    def parse(self, feature, raw: str):
        if raw == "":
            raise InputValidationError(f"Поле '{feature.label}' не заповнене")

        if feature.feature_type == FeatureType.BOOL:
            return 1.0 if raw == "True" else 0.0

        if feature.feature_type == FeatureType.STRING:
            return raw

        try:
            return float(raw)
        except ValueError:
            raise InputValidationError(f"Поле '{feature.label}' має бути числом")