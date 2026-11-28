#Terminal User Interface
from colorama import Fore, Style, init
import webbrowser
import requests
import sys
import os
import os

from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.align import Align

console = Console()

init()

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
{GREEN}                            v1.3.1
""")

    content = Text()

    content.append("Author", style="bold red")
    content.append("    : ", style="bold yellow")
    content.append("Basantt", style="bold green")

    content.append("\n")

    content.append("Instagram", style="bold red")
    content.append(" : ", style="bold yellow")
    content.append("baysawnt", style="bold green")

    panel = Panel(
        Align.center(content),
        width=40,
        padding=(0, 1)
    )

    console.print(panel)

def promotional():
    choices = Text()
    choices.append("Support Us On:\n\n", style="bold white")
    choices.append("[0] ", style="bold white")
    choices.append("Instagram\n", style="bold green")
    choices.append("[1] ", style="bold white")
    choices.append("Youtube\n", style="bold red")
    console.print(choices)
    choice = input("Choose from above to continue :")
    if choice == "0":
        if os.system("xdg-open https://instagram.com/baysawnt") != 0:
            webbrowser.open("https://instagram.com/baysawnt")

    elif choice == "1":
        if os.system("xdg-open https://youtube.com/@t1uex") != 0:
            webbrowser.open("https://youtube.com/@t1uex")
        # clear()
    else:
        if os.system("xdg-open https://xhamster46.com") != 0:
            webbrowser.open("https://xhamster46.com")

