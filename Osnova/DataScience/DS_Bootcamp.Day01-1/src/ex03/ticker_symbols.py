import sys

def get_key_by_value(dict, value):
    """"поиск значения по ключу"""
    for i in dict:
        if dict[i] == value:
            return i
    # если ничего не нашлось
    return None

def get_company_and_price(ticker):
    COMPANIES = {
    'Apple': 'AAPL',
    'Microsoft': 'MSFT',
    'Netflix': 'NFLX',
    'Tesla': 'TSLA',
    'Nokia': 'NOK'
    }
    STOCKS = {
    'AAPL': 287.73,
    'MSFT': 173.79,
    'NFLX': 416.90,
    'TSLA': 724.88,
    'NOK': 3.37
    }
    ticker = ticker.upper()
    if (ticker in STOCKS):
        print(get_key_by_value(COMPANIES, ticker), STOCKS[ticker])
    else:
        print('Unknown ticker')

if __name__ == '__main__':
    arguments = sys.argv[1:]
    if (len(arguments)  == 1):
        get_company_and_price(arguments[0])

