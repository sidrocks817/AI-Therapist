class QuotaLimitError(Exception):
    def __init__(self, api_name: str, message: str = "Quota exceeded"):
        self.api_name = api_name
        self.message = message
        super().__init__(f"[{api_name}] {message}")
