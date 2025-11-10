class Research:
    def file_reader(self):
        with open('data.csv') as file:
            print(file.read())
if __name__ == '__main__':
    new_reader = Research()
    new_reader.file_reader()