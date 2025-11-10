class Must_read:
    with open('data.csv') as file:
        print(file.read())

if __name__ == '__main__':
    mr = Must_read()