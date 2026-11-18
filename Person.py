class Person:
    """Базовий клас, що описує людину в системі супермаркету."""

    def __init__(self, person_id: int, name: str):
        self._person_id = person_id  
        self._name = name

    @property
    def person_id(self) -> int:
        return self._person_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not value.strip():
            raise ValueError("Ім'я не може бути порожнім!")
        self._name = value

    def get_role_info(self) -> str:
        """Базовий метод для демонстрації поліморфізму."""
        return f"Учасник системи: {self._name} (ID: {self._person_id})"
