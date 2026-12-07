import os
import asyncio
import discord
from discord.ext import commands
from aiohttp import web

UNMUTE_IDS = {1308158919901974669, 1311059181226299412}
KICK_ID = 1579266726023921734

intents = discord.Intents.default()
intents.members = True
intents.voice_states = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


@bot.event
async def on_ready():
    print(f"online as {bot.user} ({bot.user.id})")
    await bot.change_presence(status=discord.Status.invisible)


@bot.event
async def on_voice_state_update(member, before, after):
    if member.id not in UNMUTE_IDS:
        return
    if before.mute is False and after.mute is True:
        try:
            await member.edit(mute=False, reason="auto-unmute guard")
            print(f"unmuted {member.id}")
        except discord.Forbidden:
            print("missing Mute Members permission")
        except discord.HTTPException as exc:
            print(f"unmute failed for {member.id}: {exc}")


@bot.event
async def on_member_add(member):
    if member.id != KICK_ID:
        return
    try:
        await member.kick(reason="auto-kick on join")
        print(f"kicked {member.id} on join")
    except discord.Forbidden:
        print("missing Kick Members permission")
    except discord.HTTPException as exc:
        print(f"kick failed for {member.id}: {exc}")


async def handle(request):
    return web.Response(text="ok")


async def start_web():
    app = web.Application()
    app.router.add_get("/", handle)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", int(os.getenv("PORT", "10000")))
    await site.start()


async def main():
    await start_web()
    await bot.start("MTU3OTYzMjc2NDQyMjk3OTY0NA.G-RF5x.A0mWOKzYAUHT5_zLRUUCCNkCOCYJT4lVRJR-kM")


if __name__ == "__main__":
    asyncio.run(main())
