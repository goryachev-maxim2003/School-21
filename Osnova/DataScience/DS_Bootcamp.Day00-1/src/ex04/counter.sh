#!/bin/bash

#bash counter.sh

INPUT=../ex03/hh_position.csv

OUTPUT=hh_uniq_positions.csv

echo "\"name\",\"count\"" > $OUTPUT

j_count=0
m_count=0
s_count=0

# если вызывать while через подпроцесс, то все изменения переменных внутри подпроцесса не сохранятся

while IFS=, read -r id created_at name has_test alternate_url 
do
    # если  junior/middle, то оба прибавятся. В задании не понятно как именно нужно было сделать
    if [[ $name == *"junior"* ]]; then
        (( j_count ++ ))
    fi
    if [[ $name == *"middle"* ]]; then
        (( m_count ++ ))
    fi
    if [[ $name == *"senior"* ]]; then
        (( s_count ++ ))
    fi
done < <(tail -n +2 "$INPUT")
# <() - передача временного файла. done ожидает дисукриптор файла

echo "\"Junior\",$j_count">> $OUTPUT
echo "\"Middle\",$m_count">> $OUTPUT
echo "\"Senior\",$s_count">> $OUTPUT