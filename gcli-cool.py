#!/usr/bin/env python3
import time
import os
import readline
import subprocess as subway

config_path = os.path.expanduser("~/.gcli-conf")

print(r"""
__________
===£><3===
==========  ______________________________
=(0)==(0)= /        welcome to gcli!      \
=/|\==/|\=< tipe "help" for instructons:) |
========== \______________________________/
""")

while True:
    i = input("> ")

    if i == "q":
        break

    
    elif i == "help":
        while True:
            print (r"""comands: 

 q - quit

mkopt - makees optones run mkopt and folow in structons

ls - lists options

etc:

there is no way to delete options from the cli tool
you will need to edit out the option from the config file
run vim/nano ~/.gcli-conf
                   """)
            break
    

    elif i == "mkopt":
        while True:
            n = input("command name? > ")
            if n == "q":
                break

            c = input("command to run? > ")
            if c == "q":
                break
                                
            subway.run(f'echo -e "\\n{n}\\n{c}\\n" >> "~/.gcli-conf"', shell=True)
            break

    elif i == "ls":
        while True:
            subway.run("cat ~/.gcli-conf", shell=True)
            break
    
    else:
       with open(config_path) as w:        
                for line in w:
                    e = line.strip()
                    if e == i:
                        print(e)
                    break



else:
    print("command not found")

