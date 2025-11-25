'''
24点游戏生成器
'''

import random
import operator
import itertools

class Game24Generator:
    def __init__(self):
        self.numbers = []
        self.target = 24

    def generate_numbers(self):
        self.numbers = [random.randint(1, 13) for _ in range(4)]
        return self.numbers

    def find_solutions(self):
        ops = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv
        }
        for nums in itertools.permutations(self.numbers):
            for op1 in ops:
                for op2 in ops:
                    for op3 in ops:
                        expr1 = f"(({nums[0]} {op1} {nums[1]}) {op2} {nums[2]}) {op3} {nums[3]}"
                        expr2 = f"({nums[0]} {op1} ({nums[1]} {op2} {nums[2]})) {op3} {nums[3]}"
                        for expr in (expr1, expr2):
                            print(f"Trying expression: {expr}")
                            try:
                                if eval(expr) == self.target:
                                    yield expr
                            except ZeroDivisionError:
                                continue

if __name__ == "__main__":
    game = Game24Generator()
    numbers = game.generate_numbers()
    print(f"Generated numbers: {numbers}")
    solutions = list(game.find_solutions())
    if solutions:
        print("Solutions found:")
        for solution in solutions:
            print(solution)
    else:
        print("No solutions found.")