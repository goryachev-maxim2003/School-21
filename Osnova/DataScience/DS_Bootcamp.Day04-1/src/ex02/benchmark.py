#!/usr/bin/env python3

import timeit
import sys


def looping_through(arr):
    gmails = []
    for i in arr:
        if "@gmail" in i:
            gmails.append(i)
    return gmails


def comprehension(arr):
    return [i for i in arr if "@gmail" in i]


def func_map(arr):
    return list(map(lambda x: x if "@gmail" in x else None, arr))

def func_filter(arr):
    return list(filter(lambda x: "@gmail" in x, arr))

def main(args):
    emails = ['john@gmail.com', 'james@gmail.com',
              'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    func = {'list_comprehension': lambda: comprehension(emails),
             'loop': lambda: looping_through(emails),
             'map' : lambda: func_map(emails),
             'filter' : lambda: func_filter(emails)}
    if args[0] not in func:
        raise ValueError(f"unknown function. Available functions: {' '.join(list(func.keys()))}")
    print(timeit.timeit(func[args[0]], number=int(args[1])))


if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) == 2:
        try:
            int(args[1])
        except ValueError:
            raise ValueError("second argument must be integer")
        else:
            main(args)
