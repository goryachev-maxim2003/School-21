from config import *
from analytics import *
import logging
logging.basicConfig(level=logging.INFO, filename='analytics.log',filemode="a", format="%(asctime)s %(message)s")


if __name__ == '__main__':
    new_reader = Research(filename)
    heads_and_tails = new_reader.file_reader()
    calc = new_reader.Calculations(heads_and_tails)
    heads, tails = calc.counts()
    heads_per, tails_per = calc.fractions(heads, tails)
    anal = new_reader.Analytics(heads_and_tails)
    # предсказание
    random_calc = new_reader.Calculations(anal.predict_random(num_of_steps))
    random_heads, random_tails = random_calc.counts()
    # запись в файл
    data = report_template.format(tails+heads, tails, heads, tails_per, heads_per, num_of_steps, random_tails, random_heads)
    anal.save_file(data, output_filename, output_file_extension)