def is_valid_parentheses(s: str) -> bool:
    """
    Return True if the string contains valid, balanced parentheses.
    Only (), {}, and [] are considered valid.
    """
    # TODO: Implement stack logic to validate parentheses
    parens = {'(': ')', '{': '}', '[': ']'}
    stack = []
    for char in s:
        if char in parens:
            stack.append(char)
        elif char in parens.values():
            if not stack or parens[stack.pop()] != char:
                return False
    return not stack
