from dataclasses import dataclass
@dataclass
class ResourceBundle:
    food: int = 0
    water: int = 0
    gold: int = 0

    def total_value(self) -> int:
        """Calculate the value of these resources."""
        return self.food + self.water + (self.gold * 3)

    def is_empty(self) -> bool:
        """Return True if no resources are included."""
        return self.food == 0 and self.water == 0 and self.gold == 0