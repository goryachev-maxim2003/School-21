#!/usr/bin/env python3

import timeit


def sort_dict_values(d):
    return dict(sorted(d.items(), key=lambda x: x[1]))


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


def main():
    emails = ['john@gmail.com', 'james@gmail.com',
              'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    num = 90_000_000
    times = {'list comprehension': timeit.timeit(lambda: comprehension(emails), number=num),
             'loop': timeit.timeit(lambda: looping_through(emails), number=num),
             'map' : timeit.timeit(lambda: func_map(emails), number=num)}
    times = sort_dict_values(times)
    print(f'it is better to use a {list(times.keys())[0]}')
    print(' vs '.join(map(str, list(times.values()))))
    print(func_map(emails))


if __name__ == '__main__':
    main()
