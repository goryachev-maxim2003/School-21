#!/bin/bash

# curl -o vacancies.json "https://api.hh.ru/vacancies?text=$1&per_page=20"

# -G - метод Get
# -o файл для выхода

curl -G -o vacancies.json "https://api.hh.ru/vacancies" \
    --data-urlencode "text=$1" \
    --data-urlencode "per_page=20"

jq '.' vacancies.json > hh.json

#--data-urlencode - чтобы кодировать специальные символы, например пробел - это %20 в url
# jq '.' - форматирует json в читаемый вид

rm vacancies.json

exit 0

# sh hh.sh "text"