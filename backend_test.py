import requests
import unittest
import json
import sys

class DepecheModeRadioBackendTest(unittest.TestCase):
    def __init__(self, *args, **kwargs):
        super(DepecheModeRadioBackendTest, self).__init__(*args, **kwargs)
        self.base_url = "https://d0d1b961-4701-422c-9f92-9a999807b6ec.preview.emergentagent.com"
        self.api_url = f"{self.base_url}/api"

    def test_01_health_check(self):
        """Test the health check endpoint"""
        print("\n🔍 Testing health check endpoint...")
        response = requests.get(f"{self.api_url}/health")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "healthy")
        self.assertEqual(data["service"], "Depeche Mode Radio Backend")
        print("✅ Health check endpoint is working")

    def test_02_get_songs(self):
        """Test getting all songs"""
        print("\n🔍 Testing get songs endpoint...")
        response = requests.get(f"{self.api_url}/songs")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("songs", data)
        self.assertIn("total", data)
        self.assertIsInstance(data["songs"], list)
        self.assertGreater(len(data["songs"]), 0)
        
        # Verify Depeche Mode songs exist
        song_titles = [song["title"] for song in data["songs"]]
        expected_hits = ["Personal Jesus", "Enjoy the Silence", "Policy of Truth"]
        for hit in expected_hits:
            self.assertIn(hit, song_titles)
        
        # Verify song structure
        first_song = data["songs"][0]
        required_fields = ["id", "title", "album", "year", "duration", "cover_art"]
        for field in required_fields:
            self.assertIn(field, first_song)
            
        print(f"✅ Get songs endpoint returned {len(data['songs'])} songs")
        print(f"✅ Found major hits: {', '.join(expected_hits)}")

    def test_03_get_current_song(self):
        """Test getting current song"""
        print("\n🔍 Testing get current song endpoint...")
        response = requests.get(f"{self.api_url}/current-song")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        
        # Verify response structure
        required_fields = ["current_song", "playlist_position", "total_songs"]
        for field in required_fields:
            self.assertIn(field, data)
        
        # Verify current song structure
        current_song = data["current_song"]
        song_fields = ["id", "title", "album", "year", "duration", "cover_art"]
        for field in song_fields:
            self.assertIn(field, current_song)
            
        print(f"✅ Current song: {current_song['title']} from {current_song['album']} ({current_song['year']})")
        print(f"✅ Playlist position: {data['playlist_position']} of {data['total_songs']}")

    def test_04_next_song(self):
        """Test next song functionality"""
        print("\n🔍 Testing next song endpoint...")
        
        # Get current song first
        current_response = requests.get(f"{self.api_url}/current-song")
        self.assertEqual(current_response.status_code, 200)
        current_data = current_response.json()
        current_position = current_data["playlist_position"]
        current_song_id = current_data["current_song"]["id"]
        
        # Request next song
        next_response = requests.post(f"{self.api_url}/next-song")
        self.assertEqual(next_response.status_code, 200)
        next_data = next_response.json()
        
        # Verify next song is different
        self.assertNotEqual(next_data["current_song"]["id"], current_song_id)
        
        # Verify position incremented (or wrapped around)
        expected_position = (current_position % next_data["total_songs"]) + 1
        self.assertEqual(next_data["playlist_position"], expected_position)
        
        print(f"✅ Next song: {next_data['current_song']['title']} from {next_data['current_song']['album']}")

    def test_05_previous_song(self):
        """Test previous song functionality"""
        print("\n🔍 Testing previous song endpoint...")
        
        # Get current song first
        current_response = requests.get(f"{self.api_url}/current-song")
        self.assertEqual(current_response.status_code, 200)
        current_data = current_response.json()
        current_position = current_data["playlist_position"]
        current_song_id = current_data["current_song"]["id"]
        
        # Request previous song
        prev_response = requests.post(f"{self.api_url}/previous-song")
        self.assertEqual(prev_response.status_code, 200)
        prev_data = prev_response.json()
        
        # Verify previous song is different
        self.assertNotEqual(prev_data["current_song"]["id"], current_song_id)
        
        # Verify position decremented (or wrapped around)
        total_songs = prev_data["total_songs"]
        expected_position = total_songs if current_position == 1 else current_position - 1
        self.assertEqual(prev_data["playlist_position"], expected_position)
        
        print(f"✅ Previous song: {prev_data['current_song']['title']} from {prev_data['current_song']['album']}")

    def test_06_shuffle_playlist(self):
        """Test shuffle playlist functionality"""
        print("\n🔍 Testing shuffle playlist endpoint...")
        
        # Get current song first
        current_response = requests.get(f"{self.api_url}/current-song")
        self.assertEqual(current_response.status_code, 200)
        current_data = current_response.json()
        
        # Request shuffle
        shuffle_response = requests.post(f"{self.api_url}/shuffle")
        self.assertEqual(shuffle_response.status_code, 200)
        shuffle_data = shuffle_response.json()
        
        # Verify shuffle response
        self.assertIn("message", shuffle_data)
        self.assertIn("total_songs", shuffle_data)
        self.assertEqual(shuffle_data["message"], "Playlist shuffled")
        
        # Get new current song
        new_current_response = requests.get(f"{self.api_url}/current-song")
        self.assertEqual(new_current_response.status_code, 200)
        new_current_data = new_current_response.json()
        
        # Verify position reset to 1
        self.assertEqual(new_current_data["playlist_position"], 1)
        
        print(f"✅ Playlist shuffled successfully")

    def test_07_get_albums(self):
        """Test getting albums"""
        print("\n🔍 Testing get albums endpoint...")
        response = requests.get(f"{self.api_url}/albums")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        
        # Verify response structure
        self.assertIn("albums", data)
        self.assertIsInstance(data["albums"], list)
        self.assertGreater(len(data["albums"]), 0)
        
        # Verify album structure
        first_album = data["albums"][0]
        required_fields = ["name", "year", "song_count", "songs"]
        for field in required_fields:
            self.assertIn(field, first_album)
        
        # Verify classic albums exist
        album_names = [album["name"] for album in data["albums"]]
        expected_albums = ["Violator", "Songs of Faith and Devotion", "Ultra"]
        for album in expected_albums:
            self.assertIn(album, album_names)
            
        print(f"✅ Get albums endpoint returned {len(data['albums'])} albums")
        print(f"✅ Found classic albums: {', '.join(expected_albums)}")

    def test_08_get_radio_info(self):
        """Test getting radio info"""
        print("\n🔍 Testing get radio info endpoint...")
        response = requests.get(f"{self.api_url}/radio-info")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        
        # Verify response structure
        required_fields = ["station_name", "description", "total_songs", "current_song", "uptime", "genre"]
        for field in required_fields:
            self.assertIn(field, data)
        
        # Verify station name
        self.assertEqual(data["station_name"], "Depeche Mode Radio")
        
        # Verify genre
        self.assertIn("Electronic", data["genre"])
        
        print(f"✅ Radio info: {data['station_name']} - {data['description']}")
        print(f"✅ Genre: {data['genre']}")

def run_tests():
    suite = unittest.TestLoader().loadTestsFromTestCase(DepecheModeRadioBackendTest)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)