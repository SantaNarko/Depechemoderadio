import React, { useState, useEffect, useRef } from 'react';
import './App.css';

const App = () => {
  const [currentSong, setCurrentSong] = useState(null);
  const [isPlaying, setIsPlaying] = useState(false);
  const [volume, setVolume] = useState(70);
  const [radioInfo, setRadioInfo] = useState(null);
  const [albums, setAlbums] = useState([]);
  const [allSongs, setAllSongs] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [playlistPosition, setPlaylistPosition] = useState(0);
  const [totalSongs, setTotalSongs] = useState(0);
  const audioRef = useRef(null);

  const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || 'http://localhost:8001';

  useEffect(() => {
    fetchRadioInfo();
    fetchCurrentSong();
    fetchAlbums();
    fetchAllSongs();
  }, []);

  const fetchRadioInfo = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/radio-info`);
      const data = await response.json();
      setRadioInfo(data);
    } catch (error) {
      console.error('Error fetching radio info:', error);
    }
  };

  const fetchCurrentSong = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/current-song`);
      const data = await response.json();
      setCurrentSong(data.current_song);
      setPlaylistPosition(data.playlist_position);
      setTotalSongs(data.total_songs);
      setIsLoading(false);
    } catch (error) {
      console.error('Error fetching current song:', error);
      setIsLoading(false);
    }
  };

  const fetchAlbums = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/albums`);
      const data = await response.json();
      setAlbums(data.albums);
    } catch (error) {
      console.error('Error fetching albums:', error);
    }
  };

  const fetchAllSongs = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/songs`);
      const data = await response.json();
      setAllSongs(data.songs);
    } catch (error) {
      console.error('Error fetching songs:', error);
    }
  };

  const handlePlay = () => {
    setIsPlaying(!isPlaying);
    // Demo mode - no actual audio playback
    console.log(isPlaying ? 'Pausing' : 'Playing', currentSong?.title);
  };

  const handleNext = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/next-song`, { method: 'POST' });
      const data = await response.json();
      setCurrentSong(data.current_song);
      setPlaylistPosition(data.playlist_position);
      setIsPlaying(true);
    } catch (error) {
      console.error('Error getting next song:', error);
    }
  };

  const handlePrevious = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/previous-song`, { method: 'POST' });
      const data = await response.json();
      setCurrentSong(data.current_song);
      setPlaylistPosition(data.playlist_position);
      setIsPlaying(true);
    } catch (error) {
      console.error('Error getting previous song:', error);
    }
  };

  const handleShuffle = async () => {
    try {
      await fetch(`${BACKEND_URL}/api/shuffle`, { method: 'POST' });
      fetchCurrentSong();
    } catch (error) {
      console.error('Error shuffling playlist:', error);
    }
  };

  if (isLoading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-black via-gray-900 to-purple-900 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-purple-400 mx-auto mb-4"></div>
          <div className="text-white text-xl font-light tracking-wider">Loading Depeche Mode Radio...</div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-black via-gray-900 to-purple-900 text-white">
      {/* Header */}
      <header className="bg-black/40 backdrop-blur-md border-b border-purple-500/30">
        <div className="container mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="w-12 h-12 bg-gradient-to-r from-purple-600 to-pink-600 rounded-full flex items-center justify-center">
                <span className="text-white font-bold text-lg">DM</span>
              </div>
              <div>
                <h1 className="text-2xl font-bold tracking-wider">DEPECHE MODE</h1>
                <p className="text-purple-300 text-sm font-light">RADIO</p>
              </div>
            </div>
            <div className="text-right">
              <div className="text-purple-300 text-sm">
                🔴 LIVE • 24/7 NON-STOP
              </div>
              <div className="text-white/70 text-xs">
                {totalSongs} tracks in rotation
              </div>
            </div>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-6 py-8">
        <div className="grid lg:grid-cols-3 gap-8">
          
          {/* Main Player */}
          <div className="lg:col-span-2 space-y-6">
            
            {/* Now Playing */}
            <div className="bg-black/60 backdrop-blur-xl rounded-2xl p-8 border border-purple-500/20">
              <div className="flex items-center space-x-6">
                <div className="relative">
                  <img 
                    src={currentSong?.cover_art || "https://images.unsplash.com/photo-1587930638782-4fc81e5ae747"}
                    alt="Album Cover"
                    className="w-32 h-32 rounded-xl object-cover shadow-2xl"
                  />
                  {isPlaying && (
                    <div className="absolute inset-0 bg-purple-500/20 rounded-xl flex items-center justify-center">
                      <div className="w-8 h-8 border-2 border-white rounded-full animate-spin border-t-transparent"></div>
                    </div>
                  )}
                </div>
                
                <div className="flex-1">
                  <div className="mb-4">
                    <h2 className="text-3xl font-bold mb-2">{currentSong?.title || "Loading..."}</h2>
                    <p className="text-purple-300 text-lg">{currentSong?.album} ({currentSong?.year})</p>
                    <p className="text-white/60 text-sm mt-1">Duration: {currentSong?.duration}</p>
                  </div>
                  
                  <div className="flex items-center space-x-2 text-sm text-white/70">
                    <span>Track {playlistPosition} of {totalSongs}</span>
                    <span>•</span>
                    <span>Electronic / Synthpop</span>
                  </div>
                </div>
              </div>
              
              {/* Progress Bar (Demo) */}
              <div className="mt-6">
                <div className="w-full bg-gray-800 rounded-full h-2">
                  <div className="bg-gradient-to-r from-purple-500 to-pink-500 h-2 rounded-full animate-pulse" style={{width: isPlaying ? '45%' : '0%'}}></div>
                </div>
                <div className="flex justify-between text-xs text-white/50 mt-1">
                  <span>1:23</span>
                  <span>{currentSong?.duration || "0:00"}</span>
                </div>
              </div>
            </div>

            {/* Controls */}
            <div className="bg-black/60 backdrop-blur-xl rounded-2xl p-6 border border-purple-500/20">
              <div className="flex items-center justify-center space-x-8">
                
                <button 
                  onClick={handleShuffle}
                  className="p-3 rounded-full bg-purple-600/20 hover:bg-purple-600/40 transition-all duration-200"
                  title="Shuffle"
                >
                  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M10.59 9.17L5.41 4 4 5.41l5.17 5.17 1.42-1.41zM14.5 4l2.04 2.04L4 18.59 5.41 20 17.96 7.46 20 9.5V4h-5.5zm.33 9.41l-1.41 1.41 3.13 3.13L14.5 20H20v-5.5l-2.04 2.04-3.13-3.13z"/>
                  </svg>
                </button>

                <button 
                  onClick={handlePrevious}
                  className="p-4 rounded-full bg-white/10 hover:bg-white/20 transition-all duration-200"
                >
                  <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M6 6h2v12H6zm3.5 6l8.5 6V6z"/>
                  </svg>
                </button>

                <button 
                  onClick={handlePlay}
                  className="p-6 rounded-full bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 transition-all duration-200 shadow-2xl"
                >
                  {isPlaying ? (
                    <svg className="w-8 h-8" fill="currentColor" viewBox="0 0 24 24">
                      <path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/>
                    </svg>
                  ) : (
                    <svg className="w-8 h-8" fill="currentColor" viewBox="0 0 24 24">
                      <path d="M8 5v14l11-7z"/>
                    </svg>
                  )}
                </button>

                <button 
                  onClick={handleNext}
                  className="p-4 rounded-full bg-white/10 hover:bg-white/20 transition-all duration-200"
                >
                  <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M6 18l8.5-6L6 6v12zM16 6v12h2V6h-2z"/>
                  </svg>
                </button>

                <div className="flex items-center space-x-2">
                  <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z"/>
                  </svg>
                  <input 
                    type="range" 
                    min="0" 
                    max="100" 
                    value={volume}
                    onChange={(e) => setVolume(e.target.value)}
                    className="w-20 accent-purple-500"
                  />
                  <span className="text-xs text-white/60 w-8">{volume}%</span>
                </div>
              </div>
            </div>

            {/* Demo Notice */}
            <div className="bg-yellow-500/20 backdrop-blur-xl rounded-2xl p-6 border border-yellow-500/30">
              <div className="flex items-start space-x-3">
                <svg className="w-6 h-6 text-yellow-400 mt-1" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M1 21h22L12 2 1 21zm12-3h-2v-2h2v2zm0-4h-2v-4h2v4z"/>
                </svg>
                <div>
                  <h3 className="text-yellow-300 font-semibold mb-2">Demo Mode</h3>
                  <p className="text-yellow-200/80 text-sm">
                    This is a beautiful demo interface! To play actual Depeche Mode music, we need to integrate with:
                  </p>
                  <ul className="text-yellow-200/80 text-sm mt-2 space-y-1">
                    <li>• YouTube Music API (requires subscription for ad-free)</li>
                    <li>• Spotify Web Playback SDK</li>
                    <li>• Or other legal music streaming services</li>
                  </ul>
                </div>
              </div>
            </div>
          </div>

          {/* Sidebar */}
          <div className="space-y-6">
            
            {/* Albums */}
            <div className="bg-black/60 backdrop-blur-xl rounded-2xl p-6 border border-purple-500/20">
              <h3 className="text-xl font-bold mb-4 flex items-center">
                <svg className="w-5 h-5 mr-2 text-purple-400" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/>
                </svg>
                Albums
              </h3>
              
              <div className="space-y-3 max-h-96 overflow-y-auto">
                {albums.map((album, index) => (
                  <div key={index} className="p-3 bg-white/5 rounded-lg hover:bg-white/10 transition-all cursor-pointer">
                    <div className="flex justify-between items-center">
                      <div>
                        <div className="font-medium">{album.name}</div>
                        <div className="text-purple-300 text-xs">{album.year} • {album.song_count} tracks</div>
                      </div>
                      <div className="w-2 h-2 bg-purple-500 rounded-full animate-pulse"></div>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Radio Stats */}
            <div className="bg-black/60 backdrop-blur-xl rounded-2xl p-6 border border-purple-500/20">
              <h3 className="text-xl font-bold mb-4 text-purple-300">Station Info</h3>
              <div className="space-y-3 text-sm">
                <div className="flex justify-between">
                  <span className="text-white/60">Total Tracks:</span>
                  <span className="text-white">{allSongs.length}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-white/60">Genre:</span>
                  <span className="text-white">Electronic/Synthpop</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-white/60">Status:</span>
                  <span className="text-green-400">🔴 Live</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-white/60">Uptime:</span>
                  <span className="text-white">24/7</span>
                </div>
              </div>
            </div>

          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="bg-black/40 backdrop-blur-md border-t border-purple-500/30 mt-12">
        <div className="container mx-auto px-6 py-6">
          <div className="text-center text-white/60 text-sm">
            <p className="mb-2">🎵 Depeche Mode Radio • 24/7 Electronic Bliss • {new Date().getFullYear()}</p>
            <p className="text-xs">"Music for the Masses" - Demo Interface Ready for YouTube Integration</p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default App;