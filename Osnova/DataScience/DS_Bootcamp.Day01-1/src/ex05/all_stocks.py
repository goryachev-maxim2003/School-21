import sys

def get_key_by_value(dict, value):
    """"поиск значения по ключу"""
    for i in dict:
        if dict[i] == value:
            return i
    # если ничего не нашлось
    return None

def search(args):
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
    args = args.replace(' ', '').split(",")
    # проверяем есть ли 2 запятые подряд, то есть если ли пустота после split
    for i in args:
        if i == '':
            return 1
    # перебираем аргументы
    for arg in args:
        upper_arg = arg.upper()
        arg_with_a_capital_letter = arg[0].upper()+arg[1:].lower()
        if upper_arg in STOCKS:
            print(upper_arg, "is a ticker symbol for", get_key_by_value(COMPANIES, upper_arg))
        elif arg_with_a_capital_letter in COMPANIES:
            print(arg_with_a_capital_letter,"stock price is", STOCKS[COMPANIES[arg_with_a_capital_letter]])
        else:
            print(arg, "is an unknown company or an unknown ticker symbol")

if __name__ == "__main__":
    arguments = sys.argv[1:]
    if (len(arguments) == 1):
        search(arguments[0])