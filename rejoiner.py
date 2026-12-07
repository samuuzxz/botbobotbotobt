import asyncio
import os

import aiohttp

USER_TOKEN = os.getenv("DISCORD_USER_TOKEN")
INVITE_CODE = "CMQbAK85gR"
TARGET_GUILD_ID = os.getenv("TARGET_GUILD_ID")
POLL_EVERY = 20


async def in_guild(session):
    async with session.get("https://discord.com/api/v9/users/@me/guilds") as resp:
        if resp.status != 200:
            return None
        guilds = await resp.json()
    return any(g["id"] == TARGET_GUILD_ID for g in guilds)


async def rejoin(session):
    async with session.post(f"https://discord.com/api/v9/invites/{INVITE_CODE}", json={}) as resp:
        print(f"rejoin attempt status {resp.status}")


async def main():
    headers = {"Authorization": USER_TOKEN, "Content-Type": "application/json"}
    async with aiohttp.ClientSession(headers=headers) as session:
        while True:
            present = await in_guild(session)
            if present is False:
                await rejoin(session)
            await asyncio.sleep(POLL_EVERY)


if __name__ == "__main__":
    asyncio.run(main())
