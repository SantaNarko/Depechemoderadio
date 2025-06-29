from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from pymongo import MongoClient
import uuid
from datetime import datetime
import random

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB connection
MONGO_URL = os.environ.get('MONGO_URL')
DB_NAME = os.environ.get('DB_NAME', 'depeche_radio')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]
songs_collection = db.songs
playlists_collection = db.playlists

# Models
class Song(BaseModel):
    id: str
    title: str
    album: str
    year: int
    duration: str
    youtube_id: Optional[str] = None
    cover_art: str
    is_playing: bool = False

class Playlist(BaseModel):
    id: str
    name: str
    songs: List[str]
    current_index: int = 0

# Comprehensive Depeche Mode discography
DEPECHE_MODE_SONGS = [
    # Violator (1990)
    {"title": "Personal Jesus", "album": "Violator", "year": 1990, "duration": "3:43"},
    {"title": "Enjoy the Silence", "album": "Violator", "year": 1990, "duration": "4:20"},
    {"title": "Policy of Truth", "album": "Violator", "year": 1990, "duration": "4:55"},
    {"title": "Blue Dress", "album": "Violator", "year": 1990, "duration": "5:44"},
    {"title": "Clean", "album": "Violator", "year": 1990, "duration": "5:30"},
    
    # Songs of Faith and Devotion (1993)
    {"title": "I Feel You", "album": "Songs of Faith and Devotion", "year": 1993, "duration": "4:35"},
    {"title": "Walking in My Shoes", "album": "Songs of Faith and Devotion", "year": 1993, "duration": "5:35"},
    {"title": "Condemnation", "album": "Songs of Faith and Devotion", "year": 1993, "duration": "3:20"},
    {"title": "In Your Room", "album": "Songs of Faith and Devotion", "year": 1993, "duration": "6:26"},
    
    # Ultra (1997)
    {"title": "Barrel of a Gun", "album": "Ultra", "year": 1997, "duration": "5:30"},
    {"title": "It's No Good", "album": "Ultra", "year": 1997, "duration": "5:58"},
    {"title": "Home", "album": "Ultra", "year": 1997, "duration": "5:45"},
    {"title": "Useless", "album": "Ultra", "year": 1997, "duration": "5:09"},
    
    # Exciter (2001)
    {"title": "Dream On", "album": "Exciter", "year": 2001, "duration": "4:18"},
    {"title": "I Feel Loved", "album": "Exciter", "year": 2001, "duration": "4:12"},
    {"title": "Freelove", "album": "Exciter", "year": 2001, "duration": "6:10"},
    
    # Playing the Angel (2005)
    {"title": "Precious", "album": "Playing the Angel", "year": 2005, "duration": "4:10"},
    {"title": "A Pain That I'm Used To", "album": "Playing the Angel", "year": 2005, "duration": "4:11"},
    {"title": "John the Revelator", "album": "Playing the Angel", "year": 2005, "duration": "3:42"},
    {"title": "Suffer Well", "album": "Playing the Angel", "year": 2005, "duration": "3:49"},
    
    # Sounds of the Universe (2009)
    {"title": "Wrong", "album": "Sounds of the Universe", "year": 2009, "duration": "3:13"},
    {"title": "Peace", "album": "Sounds of the Universe", "year": 2009, "duration": "4:43"},
    {"title": "Fragile Tension", "album": "Sounds of the Universe", "year": 2009, "duration": "4:33"},
    
    # Delta Machine (2013)
    {"title": "Heaven", "album": "Delta Machine", "year": 2013, "duration": "4:45"},
    {"title": "Soothe My Soul", "album": "Delta Machine", "year": 2013, "duration": "4:15"},
    {"title": "Should Be Higher", "album": "Delta Machine", "year": 2013, "duration": "4:22"},
    
    # Spirit (2017)
    {"title": "Where's the Revolution", "album": "Spirit", "year": 2017, "duration": "4:13"},
    {"title": "Going Backwards", "album": "Spirit", "year": 2017, "duration": "4:26"},
    {"title": "Cover Me", "album": "Spirit", "year": 2017, "duration": "4:03"},
    
    # Classic hits
    {"title": "Just Can't Get Enough", "album": "Speak & Spell", "year": 1981, "duration": "3:42"},
    {"title": "Everything Counts", "album": "Construction Time Again", "year": 1983, "duration": "4:19"},
    {"title": "People Are People", "album": "Some Great Reward", "year": 1984, "duration": "3:50"},
    {"title": "Master and Servant", "album": "Some Great Reward", "year": 1984, "duration": "4:13"},
    {"title": "Strangelove", "album": "Music for the Masses", "year": 1987, "duration": "4:28"},
    {"title": "Never Let Me Down Again", "album": "Music for the Masses", "year": 1987, "duration": "4:45"},
    {"title": "Behind the Wheel", "album": "Music for the Masses", "year": 1987, "duration": "5:18"},
]

# Initialize database with Depeche Mode songs
@app.on_event("startup")
async def startup_event():
    if songs_collection.count_documents({}) == 0:
        songs_data = []
        cover_arts = [
            "https://images.pexels.com/photos/16027810/pexels-photo-16027810.jpeg",
            "https://images.pexels.com/photos/7534097/pexels-photo-7534097.jpeg",
            "https://images.unsplash.com/photo-1581270959718-ddf742175087",
            "https://images.unsplash.com/photo-1587930638782-4fc81e5ae747"
        ]
        
        for i, song in enumerate(DEPECHE_MODE_SONGS):
            song_data = {
                "id": str(uuid.uuid4()),
                "title": song["title"],
                "album": song["album"],
                "year": song["year"],
                "duration": song["duration"],
                "youtube_id": None,  # To be populated later
                "cover_art": cover_arts[i % len(cover_arts)],
                "is_playing": False
            }
            songs_data.append(song_data)
        
        songs_collection.insert_many(songs_data)
        
        # Create default playlist
        all_song_ids = [song["id"] for song in songs_data]
        random.shuffle(all_song_ids)
        
        default_playlist = {
            "id": str(uuid.uuid4()),
            "name": "Depeche Mode Radio - All Hits",
            "songs": all_song_ids,
            "current_index": 0
        }
        playlists_collection.insert_one(default_playlist)

# API Routes
@app.get("/api/songs")
async def get_all_songs():
    """Get all Depeche Mode songs"""
    songs = list(songs_collection.find({}, {"_id": 0}))
    return {"songs": songs, "total": len(songs)}

@app.get("/api/current-song")
async def get_current_song():
    """Get currently playing song"""
    playlist = playlists_collection.find_one({"name": "Depeche Mode Radio - All Hits"}, {"_id": 0})
    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist not found")
    
    current_song_id = playlist["songs"][playlist["current_index"]]
    current_song = songs_collection.find_one({"id": current_song_id}, {"_id": 0})
    
    return {
        "current_song": current_song,
        "playlist_position": playlist["current_index"] + 1,
        "total_songs": len(playlist["songs"])
    }

@app.post("/api/next-song")
async def next_song():
    """Move to next song in playlist"""
    playlist = playlists_collection.find_one({"name": "Depeche Mode Radio - All Hits"})
    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist not found")
    
    # Reset all songs to not playing
    songs_collection.update_many({}, {"$set": {"is_playing": False}})
    
    # Move to next song (loop back to start if at end)
    next_index = (playlist["current_index"] + 1) % len(playlist["songs"])
    playlists_collection.update_one(
        {"name": "Depeche Mode Radio - All Hits"},
        {"$set": {"current_index": next_index}}
    )
    
    # Set new current song as playing
    new_current_song_id = playlist["songs"][next_index]
    songs_collection.update_one(
        {"id": new_current_song_id},
        {"$set": {"is_playing": True}}
    )
    
    # Return new current song
    current_song = songs_collection.find_one({"id": new_current_song_id}, {"_id": 0})
    return {
        "current_song": current_song,
        "playlist_position": next_index + 1,
        "total_songs": len(playlist["songs"])
    }

@app.post("/api/previous-song")
async def previous_song():
    """Move to previous song in playlist"""
    playlist = playlists_collection.find_one({"name": "Depeche Mode Radio - All Hits"})
    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist not found")
    
    # Reset all songs to not playing
    songs_collection.update_many({}, {"$set": {"is_playing": False}})
    
    # Move to previous song (loop to end if at start)
    prev_index = (playlist["current_index"] - 1) % len(playlist["songs"])
    playlists_collection.update_one(
        {"name": "Depeche Mode Radio - All Hits"},
        {"$set": {"current_index": prev_index}}
    )
    
    # Set new current song as playing
    new_current_song_id = playlist["songs"][prev_index]
    songs_collection.update_one(
        {"id": new_current_song_id},
        {"$set": {"is_playing": True}}
    )
    
    # Return new current song
    current_song = songs_collection.find_one({"id": new_current_song_id}, {"_id": 0})
    return {
        "current_song": current_song,
        "playlist_position": prev_index + 1,
        "total_songs": len(playlist["songs"])
    }

@app.post("/api/shuffle")
async def shuffle_playlist():
    """Shuffle the current playlist"""
    playlist = playlists_collection.find_one({"name": "Depeche Mode Radio - All Hits"})
    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist not found")
    
    # Shuffle songs
    shuffled_songs = playlist["songs"].copy()
    random.shuffle(shuffled_songs)
    
    playlists_collection.update_one(
        {"name": "Depeche Mode Radio - All Hits"},
        {"$set": {"songs": shuffled_songs, "current_index": 0}}
    )
    
    return {"message": "Playlist shuffled", "total_songs": len(shuffled_songs)}

@app.get("/api/albums")
async def get_albums():
    """Get all albums with song counts"""
    pipeline = [
        {"$group": {
            "_id": "$album",
            "year": {"$first": "$year"},
            "songs": {"$push": "$$ROOT"},
            "count": {"$sum": 1}
        }},
        {"$sort": {"year": 1}}
    ]
    
    albums = list(songs_collection.aggregate(pipeline))
    formatted_albums = []
    
    for album in albums:
        formatted_albums.append({
            "name": album["_id"],
            "year": album["year"],
            "song_count": album["count"],
            "songs": [{"id": song["id"], "title": song["title"], "duration": song["duration"]} 
                     for song in album["songs"]]
        })
    
    return {"albums": formatted_albums}

@app.get("/api/radio-info")
async def get_radio_info():
    """Get radio station information"""
    total_songs = songs_collection.count_documents({})
    current_song_info = await get_current_song()
    
    return {
        "station_name": "Depeche Mode Radio",
        "description": "24/7 Non-stop Depeche Mode hits from all eras",
        "total_songs": total_songs,
        "current_song": current_song_info["current_song"],
        "uptime": "Always On",
        "genre": "Electronic / Synthpop / New Wave"
    }

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "Depeche Mode Radio Backend"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)