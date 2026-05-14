import base64


class Coder:
    @staticmethod
    def encode(data: str) -> str:
        return base64.b64encode(data.encode("utf-8")).decode("utf-8")

    @staticmethod
    def decode(data: str) -> str:
        return base64.b64decode(data.encode("utf-8")).decode("utf-8")