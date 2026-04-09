import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

def get_music_by_genre(genre):
    sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials())

    try:
        # serch by keyword
        results = sp.search(q=genre, type="track", limit=5)
        
        tracks = results['tracks']['items']

        if not tracks:
            return ["No songs found"]

        songs = []
        for track in tracks:
            name = track['name']
            artist = track['artists'][0]['name']
            songs.append(f"{name} - {artist}")

        return songs

    except Exception as e:
        print("DEBUG:", e)
        return ["API error"]