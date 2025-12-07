"""
MongoDB connection management for Orquestulator.
Provides singleton client and database access.
"""

from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.lib.config import config


class MongoDB:
    """Singleton MongoDB connection manager."""

    client: Optional[AsyncIOMotorClient] = None
    db: Optional[AsyncIOMotorDatabase] = None

    async def connect(self) -> None:
        """Initialize MongoDB connection with connection pooling."""
        if self.client is not None:
            return  # Already connected

        mongodb_url = config.get_mongodb_url()

        self.client = AsyncIOMotorClient(
            mongodb_url,
            minPoolSize=config.MONGODB_MIN_POOL_SIZE,
            maxPoolSize=config.MONGODB_MAX_POOL_SIZE,
        )

        self.db = self.client[config.MONGODB_DATABASE]

        print(f"MongoDB connected to {config.MONGODB_HOST}:{config.MONGODB_PORT}/{config.MONGODB_DATABASE}")

    async def disconnect(self) -> None:
        """Close MongoDB connection."""
        if self.client is not None:
            self.client.close()
            self.client = None
            self.db = None
            print("MongoDB connection closed")

    async def health_check(self) -> bool:
        """Check if MongoDB connection is healthy."""
        if self.client is None or self.db is None:
            return False

        try:
            # Ping the database
            await self.client.admin.command("ping")
            return True
        except Exception as e:
            print(f"MongoDB health check failed: {e}")
            return False

    def get_database(self) -> AsyncIOMotorDatabase:
        """Get the database instance."""
        if self.db is None:
            raise RuntimeError("Database not initialized. Call connect() first.")
        return self.db


# Global MongoDB instance
mongodb = MongoDB()
