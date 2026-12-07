import os
import asyncio
import discord
from discord.ext import commands
from aiohttp import web
from dotenv import load_dotenv

UNMUTE_IDS = {1308158919901974669, 1311059181226299412}
KICK_ID = 1579266726023921734

intents = discord.Intents.default()
intents.members = True
intents.voice_states = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


@bot.event
async def on_ready():
    print(f"online as {bot.user} ({bot.user.id})", flush=True)
    try:
        await bot.change_presence(status=discord.Status.invisible)
    except Exception as exc:
        print(f"presence failed: {exc}", flush=True)


@bot.event
async def on_voice_state_update(member, before, after):
    if member.id not in UNMUTE_IDS:
        return
    if before.mute is False and after.mute is True:
        try:
            await member.edit(mute=False, reason="auto-unmute guard")
            print(f"unmuted {member.id}", flush=True)
        except discord.Forbidden:
            print("missing Mute Members permission", flush=True)
        except discord.HTTPException as exc:
            print(f"unmute failed for {member.id}: {exc}", flush=True)


@bot.event
async def on_member_add(member):
    if member.id != KICK_ID:
        return
    try:
        await member.kick(reason="auto-kick on join")
        print(f"kicked {member.id} on join", flush=True)
    except discord.Forbidden:
        print("missing Kick Members permission", flush=True)
    except discord.HTTPException as exc:
        print(f"kick failed for {member.id}: {exc}", flush=True)


async def handle(request):
    return web.Response(text="ok")


async def start_web():
    app = web.Application()
    app.router.add_get("/", handle)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.getenv("PORT", "10000"))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    print(f"web server on 0.0.0.0:{port}", flush=True)
    return runner


async def main():
    load_dotenv()
    token = os.getenv("DISCORD_BOT_TOKEN", "").strip()
    if not token:
        raise SystemExit("DISCORD_BOT_TOKEN is not set")
    runner = await start_web()
    try:
        await bot.start(token)
    finally:
        await runner.cleanup()


if __name__ == "__main__":
    asyncio.run(main())
