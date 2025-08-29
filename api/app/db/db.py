from motor.motor_asyncio import AsyncIOMotorClient
from ..core.config import settings

client = AsyncIOMotorClient(settings.mongodb_uri)
db = client[settings.mongodb_db]

async def ensure_indexes():
    await db.users.create_index('email', unique=True)
    await db.projects.create_index('owner')
