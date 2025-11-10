#!/usr/bin/env python3

import timeit
import sys
from functools import reduce


def looping_through(n):
    sum_ = 0
    for i in range(1, n+1):
        sum_ += i**2
    return sum_


def func_reduce(n):
    return reduce(lambda a,b: a + b**2, range(1, n+1))



def main(args):
    n = int(args[2])
    func = {'loop': lambda: looping_through(n),
            'reduce': lambda: func_reduce(n)}
    if args[0] not in func:
        raise ValueError(
            f"unknown function. Available functions: {' '.join(list(func.keys()))}")
    print(timeit.timeit(func[args[0]], number=int(args[1])))


if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) == 3:
        try:
            int(args[1])
        except ValueError:
            raise ValueError("second argument must be integer")
        else:
            main(args)