#!/usr/bin/env python3

import timeit
import random
from collections import Counter


def func_counter(arr):
    return dict(Counter(arr))


def func_counter_top10(arr):
    return dict(Counter(arr).most_common(10))


def my_counter(arr):
    d = dict()
    for i in arr:
        if (d.get(i) == None):
            d[i] = 1
        else:
            d[i] += 1
    return d


def my_counter_top10(arr):
    d = my_counter(arr)
    arr = list(d.items())
    for k in range(10):
        for i in range(len(arr) - 1, 0, -1):
            if arr[i-1][1] < arr[i][1]:
                arr[i], arr[i-1] = arr[i-1], arr[i]
    return dict(arr[:10])
    # return dict(sorted(d.items(), key=lambda x: x[1], reverse=True)[:10])


def main():
    a = [random.randint(0, 100) for i in range(1_000_000)]
    num = 10
    print (
        'my function:', timeit.timeit(lambda: my_counter(a), number=num),
        '\nCounter:', timeit.timeit(lambda: func_counter(a), number=num),
        '\nmy top:', timeit.timeit(lambda: my_counter_top10(a), number=num),
        "\nCounter's top:", timeit.timeit(lambda: func_counter_top10(a), number=num)
    )




if __name__ == '__main__':
    main()
