import subprocess
import time
import os
from make_auth_profile import make_profile

def windows_authenticate(ssid, password):
    t0 = time.time()
    profile_path = make_profile(ssid, password)
    t1 = time.time()
    subprocess.run(["netsh", "wlan", "add", "profile", f"filename={profile_path}"],
                    capture_output=True, text=True)
    t2 = time.time()
    subprocess.run(
        ["netsh", "wlan", "connect", f"name={ssid}", f"ssid={ssid}"],
        capture_output=True, text=True
    )
    t3 = time.time()
    os.remove(profile_path)

    max_wait = 1.0
    interval = 0.1
    elapsed = 0
    while elapsed < max_wait:
        status = subprocess.run(["netsh", "wlan", "show", "interfaces"],
                                 capture_output=True, text=True)
        if "state                  : connected" in status.stdout.lower() and ssid.lower() in status.stdout.lower():
            print(f"profile={t1-t0:.2f}s add={t2-t1:.2f}s connect={t3-t2:.2f}s")
            return True
        time.sleep(interval)
        elapsed += interval
    print(f"STATUS: profile={t1-t0:.2f}s add={t2-t1:.2f}s connect={t3-t2:.2f}s")
    return False