from task_1.stack_class import Stack

def check_brackets_balance(brackets: str) -> str:
    """  Проверка сбалансированности скобок в строке """

    # Словарик для пар скобок
    opposite_brackets = {
        '}': '{',
        ']': '[',
        ')': '('
    }

    # Создаем пустой стек для хранения открывающих скобок
    brackets_stack = Stack()

    # Список открывающих скобок
    open_brackets = '([{'

    # Основной цикл проверки
    for bracket in brackets:
        if bracket in open_brackets:
            brackets_stack.push(bracket)
        elif bracket in opposite_brackets:
            if brackets_stack.is_empty():
                return 'Несбалансированно'
            
            last_open_bracket = brackets_stack.pop()
            if opposite_brackets[bracket] != last_open_bracket:
                return 'Несбалансированно'
        
    if brackets_stack.is_empty():
        return 'Сбалансированно'
        
    return 'Несбалансированно'