class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]

    def size(self):
        return len(self.items)


def check_balance(brackets_string):
    stack = Stack()
    brackets = {"(": ")", "[": "]", "{": "}"}
    
    for char in brackets_string:
        if char in brackets.keys():  # Если открывающая скобка
            stack.push(char)
        elif char in brackets.values():  # Если закрывающая скобка
            if stack.is_empty():
                return "Несбалансированно"
            
            opening_bracket = stack.pop()
            # Проверяем, соответствует ли открывающая скобка закрывающей
            if brackets[opening_bracket] != char:
                return "Несбалансированно"
    
    # Если после обработки всех символов стек пуст - сбалансированно
    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


# Примеры использования
if __name__ == "__main__":
    test_cases = [
        "(((([{}]))))",
        "[([])((([[[]]])))]{()}",
        "{{[()]}}",
        "}{}",
        "{{[(])]}}",
        "[[{())}]"
    ]
    
    for test in test_cases:
        result = check_balance(test)
        print(f"{test} -> {result}")