// MongoDB initialization script for Orquestulator
// This script runs automatically when the MongoDB container first starts

db = db.getSiblingDB('orquestulator');

// Create sessions collection
db.createCollection('sessions');

// Create TTL index - automatically removes expired sessions
// Sessions expire 4 hours after last_activity (14400 seconds)
db.sessions.createIndex(
    { "last_activity": 1 },
    { expireAfterSeconds: 14400 }
);

// Create unique index on session_id for fast lookups
db.sessions.createIndex(
    { "session_id": 1 },
    { unique: true }
);

print("Orquestulator database initialized successfully");
print("- Created 'sessions' collection");
print("- Created TTL index (4 hour expiration)");
print("- Created unique index on session_id");
