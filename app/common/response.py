from typing import Any


class Result:

    @staticmethod
    def success(data: Any = None, message: str = "success"):
        return {
            "code": 200,
            "message": message,
            "data": data
        }

    @staticmethod
    def fail(message: str = "error", code: int = 500):
        return {
            "code": code,
            "message": message,
            "data": None
        }