from typing import ClassVar

class CoffeeOrder:
    BASE_PRICES: ClassVar[dict[str, float]] = {
        "espresso": 200.0,
        "americano": 250.0,
        "latte": 300.0,
        "cappuccino": 320.0,
    }
    SIZE_MULTIPLIERS: ClassVar[dict[str, float]] = {
        "small": 1.0,
        "medium": 1.2,
        "large": 1.4,
    }
    MILK_SURCHARGES: ClassVar[dict[str, float]] = {
        "none": 0.0,
        "whole": 30.0,
        "skim": 30.0,
        "oat": 60.0,
        "soy": 50.0,
    }
    SYRUP_PRICE: ClassVar[float] = 40.0
    ICE_SURCHARGE: ClassVar[float] = 0.2
    MAX_SYRUP_COUNT: ClassVar[int] = 4
    MIN_SUGAR: ClassVar[int] = 0
    MAX_SUGAR: ClassVar[int] = 5

    def __init__(
        self,
        base: str,
        size: str,
        milk: str = "none",
        syrups: tuple[str, ...] = (),
        sugar: int = 0,
        iced: bool = False,
    ) -> None:
        if not base:
            raise ValueError("base cannot be empty")
        if base not in self.BASE_PRICES:
            raise ValueError(f"Invalid base: {base}")
        if not size:
            raise ValueError("size cannot be empty")
        if size not in self.SIZE_MULTIPLIERS:
            raise ValueError(f"Invalid size: {size}")
        if milk not in self.MILK_SURCHARGES:
            raise ValueError(f"Invalid milk: {milk}")
        if len(syrups) > self.MAX_SYRUP_COUNT:
            raise ValueError(f"Too many syrups (max {self.MAX_SYRUP_COUNT})")
        for s in syrups:
            if not isinstance(s, str):
                raise TypeError("All syrups must be strings")
        if not isinstance(sugar, int) or not (self.MIN_SUGAR <= sugar <= self.MAX_SUGAR):
            raise ValueError(f"Sugar must be int in [{self.MIN_SUGAR}, {self.MAX_SUGAR}]")
        if not isinstance(iced, bool):
            raise TypeError("iced must be bool")

        self.base = base
        self.size = size
        self.milk = milk
        self.syrups = syrups
        self.sugar = sugar
        self.iced = iced

        self.price = self._calc_price()
        self.description = self._build_description()

    def _calc_price(self) -> float:
        total = self.BASE_PRICES[self.base] * self.SIZE_MULTIPLIERS[self.size]
        total += self.MILK_SURCHARGES[self.milk]
        total += len(self.syrups) * self.SYRUP_PRICE
        if self.iced:
            total += self.ICE_SURCHARGE
        return round(total, 2)

    def _build_description(self) -> str:
        parts = [f"{self.size} {self.base}"]
        if self.milk != "none":
            parts.append(f"with {self.milk} milk")
        if self.syrups:
            parts.append("+" + ", ".join(self.syrups))
        if self.iced:
            parts.append("(iced)")
        if self.sugar > 0:
            parts.append(f"{self.sugar} tsp sugar")
        return " ".join(parts)

    def __str__(self) -> str:
        return f"{self.description} — {self.price:.2f}₽"


if __name__ == "__main__":
    order = CoffeeOrder("latte", "medium", "oat", ("vanilla", "caramel"), 2, True)
    print(order)

    order2 = CoffeeOrder("espresso", "small")
    print(order2)

    try:
        CoffeeOrder("mocha", "small")
    except ValueError as e:
        print(f"Error: {e}")

    try:
        CoffeeOrder("latte", "medium", syrups=("vanilla", 123))  # не строка
    except TypeError as e:
        print(f"Error: {e}")