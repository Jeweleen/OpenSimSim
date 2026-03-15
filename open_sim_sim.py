import webbrowser
import time

urls = [
    "https://mail.google.com",
    "https://mmc.udemy.com/organization/home/",
    "https://www.boot.dev/dashboard",
]

for url in urls:
    webbrowser.open_new_tab(url)
    time.sleep(1)