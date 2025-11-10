#!/bin/bash

head -n 1 1.csv > merged.csv
tail -n +2 -q *.csv >> merged.csv

# команда tail по умалчанию печатает имя файла. Флаг -q убирает эту функцию

# bash concatenator.sh