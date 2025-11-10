#!/usr/bin/env python3

import sys
from bs4 import BeautifulSoup
import requests
import pstats
import profile

def main():
    arguments = sys.argv[1:]
    if len(arguments) == 2:
        # profiler = cProfile.Profile()
        # profiler.enable()
        ticker = arguments[0]
        param = arguments[1]
        result = requests.get(
            f'https://finance.yahoo.com/quote/{ticker}/financials/', headers={'User-Agent': 'Mozilla/5.0'})
        soup = BeautifulSoup(result.text, "html.parser")
        if soup.p.text == "Thank you for your patience.":
            raise ValueError("URL does not exist")
        else:
            table = soup.find("div", class_="tableBody")
            fields_of_table = dict()
            for row in table.find_all("div", class_="row"):
                row_tuple = tuple(i.text.strip()
                                  for i in row.find_all("div", class_="column"))
                fields_of_table[row_tuple[0]] = row_tuple
        try:
            print(fields_of_table[param])
        except KeyError:
            raise ValueError("the requested field does not exist")

if __name__ == '__main__':
    p = profile.Profile()
    p.run("main()")
    pstats.Stats(p).sort_stats('cumtime').print_stats(5)

# python -m cProfile -s time financial.py 'MSFT' 'Total Revenue'

# сортировка по ncalls
# python -m cProfile -s calls financial_enganced.py 'MSFT' 'Total Revenue' > profiling-ncalls.txt

# pstats
# ./financial_enganced.py 'MSFT' 'Total Revenue' > pstats-cumulative.txt
