# Question 086: Run tasks concurrently using async and await.

import asyncio

async def download(name, sec):
    await asyncio.sleep(sec)
    return f"{name} downloaded"

async def main():
    print(await asyncio.gather(download("A", 1), download("B", 1)))

asyncio.run(main())
