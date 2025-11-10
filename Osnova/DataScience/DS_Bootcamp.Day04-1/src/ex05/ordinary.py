#!/usr/bin/env python3

import sys
import resource

def create_list(filename):
    ret = None
    try:
        with open(filename) as file:
            ret = [line for line in file]
    except:
        raise ValueError(f"can't open file {filename}")
    return ret

def main(filename):
    for i in create_list(filename):
        pass
    peak_memory_usage_gb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 ** 2)
    user_time = resource.getrusage(resource.RUSAGE_SELF).ru_utime
    system_time = resource.getrusage(resource.RUSAGE_SELF).ru_stime
    sum_of_time = user_time + system_time
    print(f'Peak Memory Usage = {peak_memory_usage_gb:.3f} GB')
    print(f'User Mode Time + System Mode Time = {sum_of_time:.2f}s')

if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) == 1:
        main(args[0])
