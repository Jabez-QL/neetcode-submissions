class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []
        for i in tokens:
            if i not in ['+', '-', '*', '/']:
                s.append(int(i))  # 1. Convert to int when pushing
            else:
                r = s.pop()       # 2. Pop right operand FIRST
                l = s.pop()       #    Pop left operand SECOND
                if i == "+":
                    s.append(l + r)
                elif i == "-":
                    s.append(l - r)  # 3. Always l - r (results can be negative)
                elif i == "*":
                    s.append(l * r)
                elif i == "/":
                    s.append(int(l / r))  # 4. Truncate toward zero
        return s.pop()