class BaseField:
    def get(self) -> str:
        raise NotImplementedError

    def set(self, value: str):
        raise NotImplementedError

    def clear(self):
        self.set("")