import sys

def is_number(string):
    for i in string:
        if i not in '1234567890':
            return False
    return True

class Research:
    def __init__(self, file_name):
        self.file_name =  file_name
    
    def file_reader(self, has_header = True):
        with open(self.file_name) as file:
            heads_and_tails = []
            # проверяем заголовок
            if has_header:
                head = file.readline()[:-1]
                head_split = head.split(',')
                if len(head_split) != 2 or is_number(head_split[0]) or is_number(head_split[1]):
                    raise ValueError("Файл неправильный! Правильный файл содержит заголовок с двумя строками, разделёнными запятой")
            # Проверяем оставшиеся строки
            for line in file.read().split('\n'):
                splited_line = line.split(',')
                if len(splited_line) != 2 or not (line == '0,1' or line == '1,0'):
                    raise ValueError("Файл неправильный! Правильный файл содержит заголовок с двумя строками, разделёнными запятой")
                else:
                    heads_and_tails.append([int(i) for i in splited_line])
            return heads_and_tails
    
    class Calculations:
        @staticmethod
        def counts(heads_and_tails):
            heads = 0
            tails = 0
            for value in heads_and_tails:
                if value[0] == 1:
                    heads+=1
                else:
                    tails+=1
            return heads, tails
        @staticmethod
        def fractions(heads, tails):
            heads_persent = heads / (heads + tails) * 100
            return heads_persent, 100 - heads_persent


if __name__ == '__main__':
    arguments = sys.argv[1:]
    if len(arguments) == 1:
        new_reader = Research(arguments[0])
        # пользователь сам указывает с заголовком файл или нет. В данном случае с заголовком
        heads_and_tails = new_reader.file_reader()
        heads, tails = new_reader.Calculations.counts(heads_and_tails)
        heads_per, tails_per = new_reader.Calculations.fractions(heads, tails)
        print(heads_and_tails)
        print(heads, tails)
        print(heads_per, tails_per)