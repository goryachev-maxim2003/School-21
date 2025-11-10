#!/usr/bin/python3
import os

if __name__ == '__main__':
    print(f"Your current virtual env is {os.environ.get('VIRTUAL_ENV')}")

# source venv1/bin/activate
# python3 venv.py