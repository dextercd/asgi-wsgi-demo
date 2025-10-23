import threading
from time import sleep
import re

sleep_for_re = re.compile(r"^/(\d+)$")

def app(environ, start_response):
    if threading.active_count() != 1:
        raise RuntimeError("Thread launched??")

    if m := sleep_for_re.search(environ["PATH_INFO"]):
        sleep_ms = int(m[1])
        sleep(sleep_ms / 1000)
        start_response("200 OK", [])
        return []
    else:
        start_response("400 Not Found")
        return []

