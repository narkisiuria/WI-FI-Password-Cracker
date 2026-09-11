import subprocess
import time
import os
from Windows_WI_FI_Cracker.make_auth_profile import make_profile

def linux_authenticate(ssid, password, timeout=15):
    result = subprocess.run(
        ["nmcli", "dev", "wifi", "connect", ssid, "password", password],
        capture_output=True, text=True, timeout=timeout
    )
    return "successfully activated" in result.stdout.lower()


