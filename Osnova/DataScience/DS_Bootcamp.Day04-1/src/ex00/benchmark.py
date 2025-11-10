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


def main():
    emails = ['john@gmail.com', 'james@gmail.com',
              'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com']
    times = {'list comprehension': timeit.timeit(lambda: comprehension(emails), number=90_000_000),
             'loop': timeit.timeit(lambda: looping_through(emails), number=90_000_000)}
    times = sort_dict_values(times)
    print(f'it is better to use a {list(times.keys())[0]}')
    print(' vs '.join(map(str, list(times.values()))))


if __name__ == '__main__':
    main()
