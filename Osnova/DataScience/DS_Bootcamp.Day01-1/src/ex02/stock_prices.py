import sys

def get_stock_price(company):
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
    # приводим вводимую строку к формату слова с заглавной буквы
    company = company[0].upper()+company[1:].lower() 
    if (company in COMPANIES):
        print(STOCKS[COMPANIES[company]])
    else:
        print("Unknown company")

if __name__ == '__main__':
    arguments = sys.argv[1:]
    if (len(arguments)  == 1):
        get_stock_price(arguments[0])
