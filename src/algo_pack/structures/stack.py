"""
Реализация структуры данных Стека(LIFO)
"""
class Stack:
    def __init__(self):
        self.items: list[int] = []

    def push(self, item: int) -> None:
        self.items.append(item)

    def pop(self) -> int:
        if len(self.items) == 0:
            raise IndexError("Стэк пуст")
        return self.items.pop()

    def peek(self) -> int:
        if len(self.items) == 0:
            raise IndexError("Стэк пуст")
        return self.items[-1]

    def __len__(self) -> int:
        return len(self.items)

    def __bool__(self):
        return len(self.items) != 0
