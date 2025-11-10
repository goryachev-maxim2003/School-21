#!/bin/bash

INPUT=../ex03/hh_position.csv

OLD_DATE=""
N=0

while IFS=, read -r id created_at name has_test alternate_url
do
    # сортировкка была по датам так что добавляем, пока не встетим новую дату
    DATE=${created_at:1:10}
    if [[ $DATE == $OLD_DATE ]]; then
        # та же дата
        echo "$id,$created_at,$name,$has_test,$alternate_url" >> $N.csv
    else
        # другая дата
        (( N++ ))
        head -1 $INPUT > $N.csv
        echo "$id,$created_at,$name,$has_test,$alternate_url" >> $N.csv
    fi
    OLD_DATE=$DATE
done < <(tail -n +2 "$INPUT")

# bash partitioner.sh