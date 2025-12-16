class Calculator:
    @staticmethod
    def apply_symbol(symbol: str, numbers: list[int]) -> int:
        if symbol == "+":
            return Calculator.sum(numbers)
        elif symbol == "*":
            return Calculator.product(numbers)
        else:
            raise ValueError(f"Unknown symbol: {symbol}")

    @staticmethod
    def sum(numbers: list[int]) -> int:
        return sum(numbers)

    @staticmethod
    def product(numbers: list[int]) -> int:
        result = 1
        for number in numbers:
            result *= number
        return result
