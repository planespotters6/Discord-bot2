import discord
from discord.ext import commands
import os
import json
from aiohttp import web
import asyncio

# ===== DATA PERSISTENCE =====
DATA_FILE = "data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"flight_plans": {}, "original_nicks": {}}

def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump({"flight_plans": flight_plans, "original_nicks": original_nicks}, f)

data = load_data()
flight_plans = data["flight_plans"]
original_nicks = data["original_nicks"]

# ===== DISCORD SETUP =====
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# ===== EVENTS =====
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

# ===== COMMANDS =====
@bot.command()
async def setcallsign(ctx, callsign: str):
    """Set your nickname to your callsign"""
    member = ctx.author
    if str(member.id) not in original_nicks:
        original_nicks[str(member.id)] = member.nick or member.name
    try:
        await member.edit(nick=callsign)
        save_data()
        await ctx.send(f"✈️ Callsign set to **{callsign}**")
    except discord.Forbidden:
        await ctx.send("❌ I don’t have permission to change your nickname.")

@bot.command()
async def resetcallsign(ctx):
    """Reset your nickname back to original"""
    member = ctx.author
    if str(member.id) in original_nicks:
        try:
            await member.edit(nick=original_nicks[str(member.id)])
            save_data()
            await ctx.send("🔄 Callsign reset to original.")
        except discord.Forbidden:
            await ctx.send("❌ I don’t have permission to change your nickname.")
    else:
        await ctx.send("⚠️ No original nickname stored for you.")

@bot.command()
async def filefp(ctx, callsign: str, *, details: str):
    """File a flight plan & auto-set nickname"""
    member = ctx.author
    if str(member.id) not in original_nicks:
        original_nicks[str(member.id)] = member.nick or member.name

    flight_plans[callsign.upper()] = {
        "pilot": member.id,
        "details": details
    }
    try:
        await member.edit(nick=callsign)
    except discord.Forbidden:
        await ctx.send("⚠️ Could not change nickname (missing permissions).")

    save_data()
    await ctx.send(f"📝 Flight plan filed for **{callsign.upper()}**. Nickname updated!")

@bot.command()
async def getfp(ctx, callsign: str):
    """Controller: View a filed flight plan"""
    if not any(role.name == "Air Traffic Controller" for role in ctx.author.roles):
        await ctx.send("❌ You don’t have permission to use this command.")
        return

    callsign = callsign.upper()
    if callsign not in flight_plans:
        await ctx.send(f"❌ No flight plan found for {callsign}")
        return

    fp = flight_plans[callsign]
    msg = f"📑 **{callsign}**\nDetails: {fp['details']}"
    await ctx.send(msg)

@bot.command()
async def clearfp(ctx, callsign: str):
    """Remove a stored flight plan"""
    callsign = callsign.upper()
    if callsign in flight_plans:
        del flight_plans[callsign]
        save_data()
        await ctx.send(f"🗑️ Flight plan for **{callsign}** cleared.")
    else:
        await ctx.send(f"❌ No flight plan found for {callsign}")

@bot.command()
async def bottest(ctx):
    """Bot status check (admins + owner only)"""
    owner_id = int(os.getenv("BOT_OWNER_ID", "0"))
    if ctx.author.guild_permissions.administrator or ctx.author.id == owner_id:
        await ctx.send("✅ Bot is running and responding!")
    else:
        await ctx.send("❌ You don’t have permission to use this command.")

# ===== HELP OVERRIDE =====
@bot.command(name="help")
async def custom_help(ctx):
    help_text = """
📖 **Bot Commands**
!setcallsign <CALLSIGN> – Set your nickname
!resetcallsign – Reset nickname
!filefp <CALLSIGN> <DETAILS> – File flight plan + auto-nickname
!getfp <CALLSIGN> – (ATC only) View a flight plan
!clearfp <CALLSIGN> – Clear a flight plan
!bottest – Admin-only test
    """
    await ctx.send(help_text)

# ===== WEB SERVER =====
async def handle_health(request):
    return web.Response(text="OK")

app = web.Application()
app.router.add_get("/health", handle_health)

async def start_webserver():
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", 5000)
    await site.start()
    print("🌐 Webserver started on port 5000")

# ===== MAIN =====
async def main():
    await start_webserver()
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("❌ DISCORD_TOKEN not found in environment variables.")
    await bot.start(token)

if __name__ == "__main__":
    asyncio.run(main())
