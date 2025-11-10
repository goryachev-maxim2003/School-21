if __name__ == '__main__':
    new_file = ""
    with open('ds.csv') as f:
        old_file = f.read()
        q_counter = 0
        for i in old_file:
            if (i == "\""):
                q_counter+=1
            elif (i == ","  and q_counter%2 == 0):
                new_file+="\t"
            else:
                new_file+=i
    with open('ds.tsv', 'w') as f:
        f.write(new_file)