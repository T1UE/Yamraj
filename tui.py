#Terminal User Interface
from colorama import Fore
import webbrowser
import requests
import sys
import os
import subprocess

RED = Fore.RED
GREEN = Fore.GREEN
CYAN = Fore.CYAN
YELLOW = Fore.YELLOW
Y = Fore.YELLOW
C = Fore.CYAN
G = Fore.GREEN

def clear():
    if os.name == "nt": 
        os.system("cls")
    else:
        os.system("clear")
def check_connection():
    try:
         requests.get("https://www.namecheap.com/visual/font-generator/checkmarks/")
         pass
    except:
        print(f"{RED}[-] {CYAN}No Internet connection !")
        sys.exit(0)


def ascii_art():
    print(f"""
    {RED}
    ██  ██ ▄████▄ ██▄  ▄██ █████▄  ▄████▄    ██
    ▀██▀  ██▄▄██ ██ ▀▀ ██ ██▄▄██▄ ██▄▄██    ██
    ██   ██  ██ ██    ██ ██   ██ ██  ██ ████▀
    {CYAN}──────────────────────────────────────────
    {GREEN}                v1.3
    """)
    print(f"""{C}
    +----------------------------------+
    | {Y}Author    : {G}Basantt{C}               |
    | {Y}Instagram : {G}baysawnt{C}         |
    +----------------------------------+
    {Fore.RESET}""")

def promotional():
    choices = f"""
    Support Us On:

    [0] {G}Instagram
    [1] {RED}Youtube
    {Fore.RESET}
    """
    print(choices)
    choice = input("Choose from above to continue :")
    if choice == "0":
        webbrowser.open("https://instagram.com/baysawnt")

    elif choice == "1":
        webbrowser.open("https://youtube.com/@t1uex", new=2)
        # clear()
    else:
        webbrowser.open("https://xhamster46.com", new=2)

