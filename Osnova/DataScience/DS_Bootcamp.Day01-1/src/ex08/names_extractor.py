import sys

def get_before_sep(str, sep):
    ret = ""
    i = 0
    while str[i] != sep:
        ret += str[i]
        i+=1
    return ret
def with_capital_word(word):
    return word[0].upper()+word[1:]

def create_tsv(file):
    with open(file) as read_f:
        emails = read_f.read().split('\n')
        new_file = "Name\tSurname\tE-mail\n"
        for email in emails:
            name = with_capital_word(get_before_sep(email, '.'))
            surname = with_capital_word(get_before_sep(email[len(name)+1:], '@'))
            new_file += f"{name}\t{surname}\t{email}\n"
        with open("employees.tsv", "w") as write_f:
            write_f.write(new_file)
if __name__ == "__main__":
    arguments = sys.argv[1:]
    if len(arguments) == 1:
        create_tsv(arguments[0])