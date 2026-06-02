from typing import Any

class Stack:
    """ Абстрактный тип данных, представляющий список элементов, организованных по принципу LIFO """

    def __init__(self, items: list[Any] | None = None):
        self.items = list(items) if items is not None else []

    def _is_empty(self) -> bool:
        """ Проверяет пустой стек или нет """
        return len(self.items) == 0

    def push(self, item: Any) -> None:
        """ Добавляет новый элемент в стек """
        self.items.append(item)

    def pop(self) -> Any:
        """ Удаляет и возвращает верхний элемент стека """
        if self._is_empty():
            raise IndexError("Stack is empty")
        return self.items.pop()

    def peek(self) -> Any:
        """ Возвращает верхний элемент стека. Стек не меняется """
        if self._is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]
        
    def size(self) -> int:
        """ Возвращает количество элементов стека """
        return len(self.items)