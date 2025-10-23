from asyncio import sleep
import threading
import re

sleep_for_re = re.compile(r"^/(\d+)$")

async def app(scope, receive, send):
    if threading.active_count() != 1:
        raise RuntimeError("Thread launched??")

    # /<number> sleep for that many milliseconds and return 200 OK
    if m := sleep_for_re.search(scope["path"]):
        sleep_ms = int(m[1])
        await sleep(sleep_ms / 1000)
        await send({"type": "http.response.start", "status": 200})
    else:
        await send({"type": "http.response.start", "status": 404})

    await send({"type": "http.response.body"})

