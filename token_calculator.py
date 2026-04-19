# token_calculator.py

class TokenCalculator:
    def __init__(self, token_price, tokens_per_package):
        self.token_price = token_price
        self.tokens_per_package = tokens_per_package

    def price_per_token(self):
        return self.token_price / self.tokens_per_package

    def cost_per_minute(self, tokens_per_minute):
        return tokens_per_minute * self.price_per_token()

    def estimate_session_cost(self, tokens_per_minute, duration_minutes):
        return self.cost_per_minute(tokens_per_minute) * duration_minutes


# Example usage
if __name__ == "__main__":
    calculator = TokenCalculator(token_price=100, tokens_per_package=1000)

    print("Preço por token:", calculator.price_per_token())
    print("Custo por minuto:", calculator.cost_per_minute(5))
    print("Custo sessão (10 min):", calculator.estimate_session_cost(5, 10))
