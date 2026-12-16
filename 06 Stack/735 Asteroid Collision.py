class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack=[]
        for i in asteroids:
            survive=True
            while stack and stack[-1]>0 and i<0:
                if stack[-1]<abs(i):
                    stack.pop()
                elif stack[-1]==abs(i):
                    stack.pop()
                    survive=False
                    break
                else:
                    survive=False
                    break

            if survive:
                stack.append(i)
        return stack
