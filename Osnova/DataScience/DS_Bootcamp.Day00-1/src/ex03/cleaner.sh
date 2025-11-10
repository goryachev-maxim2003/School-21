#!/bin/bash

# запуск bash cleaner.sh
# в sh нет конструкций ${string:1}

INPUT=../ex02/hh_sorted.csv

OUTPUT=hh_position.csv

# добавляем заголовок
head -1 $INPUT > $OUTPUT

tail -n +2 $INPUT | while IFS=, read -r id created_at name has_test alternate_url
do
    low_name=$(echo "$name" | tr '[:upper:]' '[:lower:]')
    new_name=""
    # поиск подстроки в строке: "$string" == *"substring"*
    if [[ $low_name == *"junior"* ]]; then
        new_name="$new_name/junior"
    fi
    if [[ $low_name == *"middle"* ]]; then
        new_name="$new_name/middle"
    fi
    if [[ $low_name == *"senior"* ]]; then
        new_name="$new_name/senior"
    fi
    
    # -, если ничего нет
    if [[ ! $new_name ]]; then
        new_name="-"
    else
        new_name=${new_name:1}
    fi
    # ${new_name:1} - удаляем первый символ - лишний слэш
    echo "$id,$created_at,$new_name,$has_test,$alternate_url" >> $OUTPUT
done