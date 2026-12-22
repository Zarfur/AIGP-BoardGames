import asyncio
from controller import Controller
from agent import MinimaxBot, RandomBot


async def main():
    
    app = Controller(MinimaxBot(4), MinimaxBot(1))
    #app = Controller(None, RandomBot())
    
    await app.run()

asyncio.run(main())