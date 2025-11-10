import sys
# letter_starter.py john.smith@corp.com

def print_letter(email):
    with open("employees.tsv") as f:
        d = dict( \
            [ \
                [ \
                    line.split('\t')[i] \
                    for i in [2, 0] \
                ] \
                for line in f.read()[:-1].split("\n")[1:] \
            ] \
        )
    print(f"Dear {d[email]}, welcome to our team. We are sure that it will be a pleasure to work with you. That’s a precondition for the professionals that our company hires.")

if __name__ == "__main__":
    arguments = sys.argv[1:]
    if len(arguments) == 1:
        print_letter(arguments[0])