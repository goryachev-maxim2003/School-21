#!/usr/bin/env python3

import subprocess
import sys
from bs4 import BeautifulSoup
from time import sleep


def get_fields_of_table(ticker):
    # -s -A Mozilla/5.0 - используем userAgent чтобы не получать ошибку Too Many Requests
    result = subprocess.run(
        f'curl -s -A Mozilla/5.0 https://finance.yahoo.com/quote/{ticker}/financials/'.split(), capture_output=True, text=True)
    soup = BeautifulSoup(result.stdout, "html.parser")
    if soup.p.text == "Thank you for your patience.":
        raise ValueError("URL does not exist")
    else:
        table = soup.find("div", class_="tableBody")
        fields_of_table = dict()
        for row in table.find_all("div", class_="row"):
            row_tuple = tuple(i.text.strip()
                              for i in row.find_all("div", class_="column"))
            fields_of_table[row_tuple[0]] = row_tuple
    return fields_of_table

def field_info(fields_of_table, param):
    ret = None
    try:
        ret = fields_of_table[param]
    except KeyError:
        raise ValueError("the requested field does not exist")
    return ret


if __name__ == '__main__':
    arguments = sys.argv[1:]
    if len(arguments) == 2:
        ticker = arguments[0]
        param = arguments[1]
        print(field_info(get_fields_of_table(ticker), param))