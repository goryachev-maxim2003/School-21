def to_dict():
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
    d = dict()
    for i in list_of_tuples:
        key, value = i[1], i[0]
        if (key in d):
            d[key] += (value,) #запятая нужна для создания одноэлеементного кортежа
        else:
            d[key] = (value,) 
    for key, value in d.items():
        for v in value:
            print(f"'{key}' : '{v}'")
if __name__ == "__main__":
    to_dict()

# Подумайте о том, почему порядок не обязательно идентичен порядку в примере

# До версии Python 3.7 порядок вставки элементов в словарь не гарантировался. Это означает, 
# что даже если вы добавляли элементы в определённом порядке, при итерации по словарю они 
# могли возвращаться в другом порядке. Это связано с тем, что до этой версии словари использовали 
# хеш-таблицы, и порядок зависел от внутренней реализации.