from discord_token import *
from random import randint
import logging
import requests
from config import *

def is_number(string):
    for i in string:
        if i not in '1234567890':
            return False
    return True

class Research:
    def __init__(self, file_name):
        self.file_name =  file_name
        logging.info("Research object has been created")
    
    def file_reader(self, has_header = True):
        heads_and_tails = []
        try:
            with open(self.file_name) as file:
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
                logging.info(f"file {self.file_name} has been read")
        except Exception:
            logging.error("File hasn't been read")
            self.send_message_in_telegram(False)
            raise
        self.send_message_in_telegram(True)
        return heads_and_tails
    
    def send_message_in_telegram(self, ok):
        URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        text = 'The report has been successfully created' if ok else "The report hasn’t been created due to an error"
        payload = {
            'chat_id': chat_id,
            'text': text
        }

        response = requests.post(URL, json=payload)

        if response.status_code == 200:
            message_data = response.json()
        else:
            print(f"Ошибка: {response.text}")

    
    class Calculations:
        def __init__(self, heads_and_tails):
            self.heads_and_tails = heads_and_tails
            logging.info("Calculations object were created")

        def counts(self):
            heads = 0
            tails = 0
            for value in self.heads_and_tails:
                if value[0] == 1:
                    heads+=1
                else:
                    tails+=1
            logging.info("Heads and tails were counted")
            return heads, tails
        
        def fractions(self, heads, tails):
            heads_percent = heads / (heads + tails) * 100
            logging.info("fractions were calculated")
            return heads_percent, 100 - heads_percent
        
    class Analytics(Calculations):
        def predict_random(self, num):
            logging.info("The prediction was calculated")
            return [[1, 0] if randint(0, 1) else [0, 1] for _ in range(num)]
        
        def predict_last(self):
            logging.info("Last prediction was calculated")
            return self.heads_and_tails[-1]
        
        def save_file(self, data, filename, extension):
            with open(f"{filename}.{extension}", 'w') as file:
                file.write(data)
            logging.info("Last prediction was calculated")