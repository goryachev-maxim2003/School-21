#!/usr/bin/python3

import os
import subprocess

def check_venv():
    virtual_env = os.environ.get('VIRTUAL_ENV')
    if virtual_env==None:
        return False
    dirs = virtual_env.split('/')
    if len(dirs) >= 4 and dirs[-1]=='venv' and dirs[-2]=='ex02' and dirs[-3]=='src' and dirs[-4]=='DS_Bootcamp.Day03-1':
        return True
    else:
        return False

if __name__ == '__main__':
    if check_venv():
        subprocess.run("pip install beautifulsoup4 pytest".split())
        result = subprocess.run("pip freeze".split(), capture_output=True, text=True)
        with open("requirements.txt", 'w') as file:
            file.write(result.stdout)
        print(result.stdout)
    else:
        raise SystemError("Вы должны активировать окружение DS_Bootcamp.Day03-1/src/ex02/venv")