class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for x in operations:
            if x == '+':
                l = stack[-1]
                sl = stack[-2]
                stack.append(l+sl)
            elif x == "D":
                l = stack[-1] 
                stack.append(l * 2)
            elif x == "C":
                stack.pop()
            else:
                stack.append(int(x))
        return sum(stack)

        