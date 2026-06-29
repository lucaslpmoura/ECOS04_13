import asyncio
import aiohttp
import requests
import time
import json

addr = "162.35.172.66"
port = "8080"
N = 1000 # numero de requsições totais


async def request(session, url):
    try:
        async with session.get(url) as response:
            await response.read()
    except Exception:
        pass


def test(req_rate, file_size):

    url = f"http://{addr}:{port}/{file_size}kB"

    req_interval = 1 / req_rate  # s/req (intervalo entre req.)


    print(f'''
    Test params:
    File Size: {file_size} kB
    Request Rate: {req_rate} req./s
    N = {N}
    ''')
    print ("Starting test...")
    async def main():
        connector = aiohttp.TCPConnector(limit=0)

        async with aiohttp.ClientSession(connector=connector) as session:

            tasks = []

            start = time.perf_counter()

            for i in range(N):

                target = start + i * req_interval

                now = time.perf_counter()

                if target > now:
                    await asyncio.sleep(target - now)

                tasks.append(asyncio.create_task(request(session, url)))

            await asyncio.gather(*tasks)

    asyncio.run(main())

    print(f"Finished test after {N} requests.")


for i in (100, 500, 1000):
    for f in (5, 50, 500):
        time.sleep(5)
        test(req_rate=i, file_size=f)
        print("Waiting to begin next test...")


    print("Tests finished, requesting results...")
    time.sleep(5)

    for f in (5, 50, 500):
        result = requests.get(f"http://{addr}:{port}/stats?filesize={f}")
        data = result.json()
        with open(f'./data/{i}_{f}kb.json', 'x') as f:
            json.dump(data, f)

    time.sleep(5)
    print("Clearing server data...")
    requests.get(f"http://{addr}:{port}/clear")
    time.sleep(5)
    print("Proceding to next test...")
    time.sleep(2)