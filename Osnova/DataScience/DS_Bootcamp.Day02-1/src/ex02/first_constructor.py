import sys

def is_number(string):
    for i in string:
        if i not in '1234567890':
            return False
    return True

class Research:
    def __init__(self, file_name):
        self.file_name =  file_name
    def file_reader(self):
        with open(self.file_name) as file:
            full_file = ''
            # проверяем заголовок
            head = file.readline()[:-1]
            head_split = head.split(',')
            if len(head_split) != 2 or is_number(head_split[0]) or is_number(head_split[1]):
                raise ValueError("Файл неправильный! Правильный файл содержит заголовок с двумя строками, разделёнными запятой")
            else:
                full_file += head + '\n'
            # Проверяем оставшиеся строки
            for line in file.read().split('\n'):
                line_values = line.split(',')
                if len(line_values) != 2 or not \
                    (line_values[0] == '1' and line_values[1] == '0' \
                    or line_values[0] == '0' and line_values[1] == '1'):
                    raise ValueError("Файл неправильный! Правильный файл содержит заголовок с двумя строками, разделёнными запятой")
                else:
                    full_file += line + '\n'
            print(full_file[:-1]) # в конце убираем лишний \n


if __name__ == '__main__':
    arguments = sys.argv[1:]
    if len(arguments) == 1:
        new_reader = Research(arguments[0])
        new_reader.file_reader()