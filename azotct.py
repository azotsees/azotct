import time
import random
from rich.console import Console
from rich.table import Table
from rich import print
import os
import platform
console = Console()
import zipfile
import subprocess
from itertools import product
from ascii_magic import AsciiArt
#modüller

def headertxt():
    integer = random.randint(1,3)

    rainbow_colors = [
        "red", "orange3", "yellow", "green", "blue", "deep_sky_blue1", "purple"
    ]
    if integer == 1:
        art = r"""
         ________  ________  ________  _________  ________ _________   
        |\   __  \|\_____  \|\   __  \|\___   ___\\   ____\\___   ___\ 
        \ \  \|\  \\|___/  /\ \  \|\  \|___ \  \_\ \  \___\|___ \  \_| 
         \ \   __  \   /  / /\ \  \\\  \   \ \  \ \ \  \       \ \  \  
          \ \  \ \  \ /  /_/__\ \  \\\  \   \ \  \ \ \  \____   \ \  \ 
           \ \__\ \__\\________\ \_______\   \ \__\ \ \_______\  \ \__\
            \|__|\|__|\|_______|\|_______|    \|__|  \|_______|   \|__|
        """
    elif integer == 2:
        art = r"""
         ░▒▓██████▓▒░░▒▓████████▓▒░░▒▓██████▓▒░▒▓████████▓▒░▒▓██████▓▒░▒▓████████▓▒░ 
        ░▒▓█▓▒░░▒▓█▓▒░      ░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░     
        ░▒▓█▓▒░░▒▓█▓▒░    ░▒▓██▓▒░░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░  ░▒▓█▓▒░        ░▒▓█▓▒░     
        ░▒▓████████▓▒░  ░▒▓██▓▒░  ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░  ░▒▓█▓▒░        ░▒▓█▓▒░     
        ░▒▓█▓▒░░▒▓█▓▒░░▒▓██▓▒░    ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░  ░▒▓█▓▒░        ░▒▓█▓▒░     
        ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░     
        ░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░░▒▓██████▓▒░  ░▒▓█▓▒░   ░▒▓██████▓▒░  ░▒▓█▓▒░     
        """
    elif integer == 3:
        art = r"""
          ▄▄▄▄                      ▄▄▄▄▄▄▄       
        ▄██▀▀██▄              ██   ███▀▀▀▀▀  ██   
        ███  ███ ▀▀▀██ ▄███▄ ▀██▀▀ ███      ▀██▀▀ 
        ███▀▀███   ▄█▀ ██ ██  ██   ███       ██   
        ███  ███ ▄██▄▄ ▀███▀  ██   ▀███████  ██   
        """    
    else:
        console.print("Error occured") 

    lines = art.splitlines()
    
    for line in lines:
            for i, char in enumerate(line):
                # Skip empty spaces to prevent unnecessary color codes
                if char == " ":
                    console.print(" ", end="")
                    continue
                
                color = rainbow_colors[i % len(rainbow_colors)]
                # We use 'style=' and ensure the print is contained
                console.print(char, style=color, end="")
        
            # This empty print() resets the line. 
            # Adding style="default" or "" ensures no color carries over.
            console.print("", style="default")

def aboutsection():
    print("""
AzotCT is a custom-built terminal interface designed for 
streamlined command execution and system management. 
Built with a focus on speed, aesthetics, and efficiency.
        """)

def commandselection():
    print("""
#################################################
        1: [bold green]start[/bold green]
        2: [bold yellow]about[/bold yellow]
        3: [bold dark_red]help[/bold dark_red]
        4: [bold purple]config[/bold purple]
#######s##########################################            
""")
    entry = input("> " )
    match entry:
        case "1":
            main()
        case "2":
            aboutsection()
        case "3":
            pass
        case "4":
            pass
        case _:
            print("Invalid Option!")

def main():
    print("Starting AzotCT...")
    for dot in [".","..","..."]:


        print(dot)
        time.sleep(0.5)
    key = True
    print("AzotCT has loaded\n")
    while key == True:
            entry = console.input(">>> ")
            commands(entry)
    
def commands(entry):
    match entry:
        case "location":
            return console.print(os.getcwd())
        case "exit":
            quit()
        case "sys":
            sys_info = os.uname()
            user = os.getlogin()
            host = sys_info.nodename
            
            # 1. Create a layout grid (table with no borders)
            table = Table.grid(padding=3)
            table.add_column("Logo", justify="center")
            table.add_column("Info")

            # 2. Process the image
            try:
                # Replace 'logo.png' with your actual filename
                # columns=35-45 is usually the 'sweet spot' for side-logos
                my_art = AsciiArt.from_image('azot.jpg') 
                image_output = my_art.to_ascii(columns=40, monochrome=False)
            except Exception:
                # Fallback if image is missing
                image_output = "[bold blue]   /\\\n  /  \\\n /    \\\n/______\\[/]"

            # 3. Build the info text block
            header = f"[bold green]{user}@{host}[/]"
            sep = "[white]" + ("-" * len(f"{user}@{host}")) + "[/]"
            
            label_style = "bold light_sky_blue1"
            info_text = f"{header}\n{sep}\n"
            info_text += f"[{label_style}]OS        :[/ ] {sys_info.sysname} {sys_info.machine}\n"
            info_text += f"[{label_style}]Host      :[/ ] {host}\n"
            info_text += f"[{label_style}]Kernel    :[/ ] {sys_info.release}\n"
            info_text += f"[{label_style}]Uptime    :[/ ] {int(time.clock_gettime(time.CLOCK_BOOTTIME) // 3600)}h\n"
            info_text += f"[{label_style}]Shell     :[/ ] python {platform.python_version()}\n\n"
            
            # Add the color palette at the end of the text block
            palette = "".join([f"[{color}]███[/]" for color in ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]])
            info_text += palette

            # 4. Add the image string and text block as one row
            table.add_row(image_output, info_text)

            # 5. Print the finished layout
            console.print(table)

        case "azotools":
            # 1. Define the helper functions
            def get_zip_path():
                try:
                    cmd = ['zenity', '--file-selection', '--title=Select your ZIP file', '--file-filter=*.zip']
                    path = subprocess.check_output(cmd).decode('utf-8').strip()
                    return path
                except subprocess.CalledProcessError:
                    return None

            # 2. The actual execution logic
            zip_path = get_zip_path()
            if not zip_path:
                console.print("[bold red]No file selected. Returning to terminal...[/bold red]")
                return

            console.print(f"[bold cyan][!] Target Loaded:[/bold cyan] {os.path.basename(zip_path)}")
            keys = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","r","s","t","u","v","y","z"]
            counter = 0

            with console.status("[bold green]Cracking ZIP...") as status:
                for length in range(1, 9):
                    for guess_tuple in product(keys, repeat=length):
                        g = "".join(guess_tuple)
                        counter += 1
                        
                        # Update the status message instead of flooding with prints
                        if counter % 500 == 0:
                            status.update(f"[bold yellow]Attempting length {length}:[/bold yellow] {g} ({counter} tries)")

                        try:
                            with zipfile.ZipFile(zip_path) as zf:
                                zf.extractall(pwd=g.encode())
                            
                            console.print(f"\n[bold green][+] SUCCESS![/bold green]")
                            console.print(f"Password found: [bold white on green]{g}[/bold white on green]")
                            console.print(f"Total attempts: {counter}")
                            return # Exit the command and go back to terminal loop
                        except:
                            continue
            
        case _:
            print("[bold red]Command not recognized. Type 'help' for info.[/bold red]")   
            

#Loadprint

print("AzotCT terminal loading..")
for dot in [".","..","..."]:
    print(dot)
    time.sleep(0.5)

  

headertxt()
commandselection()  


