import pygame
import asyncio
from controller import Controller
from agent import MinimaxBot, RandomBot


async def main():
    
    app = Controller(None, MinimaxBot(5))
    #app = Controller(None, RandomBot())
    
    await app.run()

asyncio.run(main())