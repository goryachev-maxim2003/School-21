def get_keys_by_value(dict, value):
    """"поиск значения по ключу"""
    ret = []
    for i in dict:
        if dict[i] == value:
            ret+=[i]
    # если ничего не нашлось
    return ret

def d_sort():
    list_of_tuples = [
    ('Russia', '25'),
    ('France', '132'),
    ('Germany', '132'),
    ('Spain', '178'),
    ('Italy', '162'),
    ('Portugal', '17'),
    ('Finland', '3'),
    ('Hungary', '2'),
    ('The Netherlands', '28'),
    ('The USA', '610'),
    ('The United Kingdom', '95'),
    ('China', '83'),
    ('Iran', '76'),
    ('Turkey', '65'),
    ('Belgium', '34'),
    ('Canada', '28'),
    ('Switzerland', '26'),
    ('Brazil', '25'),
    ('Austria', '14'),
    ('Israel', '12')
    ]
    d = dict(list_of_tuples)
    # set, чтобы убрать дубликаты
    for v in sorted([int(i) for i in set(d.values())], reverse=True):
        for country in sorted(get_keys_by_value(d, str(v))):
            print(country)
if __name__ == "__main__":
    d_sort()

