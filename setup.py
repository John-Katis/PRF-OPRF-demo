import secrets
from colorama import Back, Style

p = 983531983579983617983777983791983819   # 36 digit prime number
g = 5                                      # generator



def random_scalar():
    return secrets.randbelow(p - 2) + 1



def run_setup():
    try:
        open("server_key.txt", "x").write(str(random_scalar()))
        print(Back.GREEN + "Generated new server key." + Style.RESET_ALL)
    except FileExistsError:
        print(Back.GREEN + "Server key already exists." + Style.RESET_ALL)
        pass
    