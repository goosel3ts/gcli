#!/usr/bin/env python3
import os
import subprocess as subway

CONFIG_FILE = os.path.expanduser("~/.gcli-conf")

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
            print (r"""
comands: 

q - quit

mkopt - makees optones run mkopt and folow in structons

ls - lists options

etc:

there is no way to delete or edit options from the cli tool
you will need to edit out the option from the config file
run vim/nano ~/gcli-conf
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

            subway.run(f'echo -e "{n}\\n{c}" >> "{CONFIG_FILE}"', shell=True)
            print(f"Saved {n}!")
            break

    elif i == "ls":
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, "r") as f:
                lines = [line.strip() for line in f if line.strip()]
            for idx in range(0, len(lines), 2):
                if idx + 1 < len(lines):
                    print(f"{lines[idx]} -> {lines[idx + 1]}")
        else:
            print("No saved commands yet.")

    else:
        found = False
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, "r") as f:
                lines = [line.strip() for line in f if line.strip()]

            for idx in range(0, len(lines), 2):
                if idx + 1 < len(lines) and lines[idx] == i:
                    subway.run(lines[idx + 1], shell=True)
                    found = True
                    break

        if not found:
            print("command not found")

