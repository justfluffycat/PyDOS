import datetime
import os
import urllib.request

print("Welcome to PyDOS 1.0")
print("type 'help' to see all commands")

while True:
    cmd = input("user@PyDOS:~$ ").strip()

    if cmd in ("exit", "shutdown", "poweroff"):
        break
    elif cmd == "help":
        print("All Commands")
        print("ver         - show version")
        print("date        - show date and time")
        print("clear       - clear the terminal")
        print("curl (url)  - transferring data to and from servers using URLs")
        print("echo (text) - display text to the screen")
    elif cmd == "ver":
        print("PyDOS Version 1.0")
    elif cmd == "date":
        print(datetime.datetime.now().strftime("%H:%M:%S"))
    elif cmd == "clear":
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")
    elif cmd.startswith("curl "):
        url = cmd[5:].strip()
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        req = urllib.request.Request(
            url, headers={"User-Agent": "Mozilla/5.0 (PyDOS; PyDOS System 1.0_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Python/urllib"}
        )
        try:
            with urllib.request.urlopen(req, timeout=10) as res:
                print(res.read().decode("utf-8", errors="replace"))
        except Exception as e:
            print("Error:", e)
    elif cmd == "echo" or cmd.startswith("echo "):
        text = cmd[4:].strip()
        if len(text) >= 2 and text[0] == text[-1] and text[0] in ('"', "'"):
            text = text[1:-1]
        print(text)
    elif cmd == "":
        pass
    else:
        print(f"Error: Unknown Command '{cmd}'")
