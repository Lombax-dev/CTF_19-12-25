import aiohttp
import asyncio
import re

base_url = "http://127.0.0.1:8080/.hidden/"
pattern = re.compile(r'[A-Fa-f0-9]{64}')

async def fetch(session, url):
    try:
        async with session.get(url) as resp:
            text = await resp.text()
            return url, text
    except:
        return url, ""

async def get_dirs(session, url):
    url, text = await fetch(session, url)
    return re.findall(r'href="([^"/]+)/"', text)

async def get_flag(session, url):
    readme_url = url + "README"
    url, content = await fetch(session, readme_url)
    match = pattern.search(content)
    if match:
        print(f"\n✅ FLAG trouvé dans: {url}")
        print(f"🎯 {match.group(0)}")
        return True
    return False

async def explore(session, url):
    dirs = await get_dirs(session, url)
    tasks = []
    for d in dirs:
        full_url = url + d + "/"
        tasks.append(get_flag(session, full_url))
        tasks.append(explore(session, full_url))  # récursif
    results = await asyncio.gather(*tasks)
    return any(results)

async def main():
    print("🚀 Recherche asynchrone du flag...")
    async with aiohttp.ClientSession() as session:
        found = await explore(session, base_url)
        if not found:
            print("❌ Aucun flag trouvé.")

# Lancer le programme
asyncio.run(main())
