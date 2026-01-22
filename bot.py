import asyncio
import os
import discord
from dotenv import load_dotenv
import random
from discord.ext import commands
from discord import app_commands
from typing import Optional
from getData import selectDrivers
from getData import selectAllDrivers
from getData import selectEvents
from getData import selectAllEvents
from getData import selectAllTimes
from getData import selectLineups
from getData import selectLineupsByDriver
from getData import selectLineup


load_dotenv(override=True)

load_dotenv()

token = os.getenv("DISCORD_TOKEN")
if token is None:
    raise ValueError("DISCORD_TOKEN environment variable is not set")

GUILD_ID = 1460326228383895606
guild = discord.Object(id=GUILD_ID)
#intents, to takie permisja, dla bgota typu że widzi kto dołącza   
#liczbe wiadomości idt itp
#więc tutaj ustawiamy te permisje na default
intents = discord.Intents.default()  
#tutaj istawiamy kiedy bot na czytanie wiadomości
intents.message_content = True
#ustawiamy jego prefix
client = commands.Bot(command_prefix="!", intents = intents) 

@client.event
async def on_ready():
    print(f"zalogowano jako {client}")
    try:
        #synchronizuje drzewo (potrzebne po to aby wyświtlało się dropdown menu)
        client.tree.copy_global_to(guild=guild)
        synced = await client.tree.sync(guild=guild)
        print(f"Synced {len(synced)} command(s) to guild")
    except Exception as e:
        print(f"coś sie zjebało {e}")    

@client.tree.command(name = "play", description="play")
async def on_message(interaction: discord.Interaction, driver1: str, driver2: str, driver3: Optional[str] = None,driver4: Optional[str] = None, driver5: Optional[str] = None, driver6: Optional[str] = None, driver7: Optional[str] = None, driver8: Optional[str] = None, driver9: Optional[str] = None):
    #ta linijka to w skrócie "oczekuj interakcji, przez prefix i odpowiedź wiadomością"
    # Zbierz wszystkie argumenty w listę i odfiltruj None/""
    drivers = [driver1, driver2, driver3, driver4, driver5, driver6, driver7, driver8, driver9]
    drivers = [d for d in drivers if d and d.strip()]  # odfiltruj None/empty
    drivers = ' '.join(drivers) # zamieniam tablice na Stringa, z wszystkimi odfiltrowanymi nazwami
        


    await interaction.response.send_message(f"Kierowcy {drivers}")
    
@client.tree.command(name="selectlineup", description="see")   
async def select_command(interaction: discord.Interaction, lineup_id : int):
    rows = await asyncio.to_thread(selectLineup, lineup_id) 
    # przenosze do innego wątku żeby nie blokować event loopa
    if rows:
        result = "\n".join([str(row) for row in rows])
        await interaction.response.send_message(f"```{result}```")
    else:
        await interaction.response.send_message("Brak wyników")


client.run(token)
