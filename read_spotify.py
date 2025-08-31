import os

import csv
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

load_dotenv()

client_id = os.getenv("SPOTIPY_CLIENT_ID")
client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
spotify = spotipy.Spotify(client_credentials_manager=
                          SpotifyClientCredentials(client_id, client_secret))
spotify.trace = False

def get_playlist_tracks(username, playlist_id):
    results = spotify.user_playlist_tracks(username, playlist_id)
    tracks = results['items']
    while results['next']:
        results = spotify.next(results)
        tracks.extend(results['items'])
    return tracks


playlists =  {
    "hard":"https://open.spotify.com/playlist/0aZGV4YWuGYF2pUWcr3lhA?si=0c113271ef844b2e",
    "progresive_house":"https://open.spotify.com/playlist/01JugwIND3rJUXmVNWvMND?si=7c1f97abed2b4aa1", 
    "chill":"https://open.spotify.com/playlist/2GddILK3pyphDLT4FasXAn?si=380c7b1fcca34504", 
    "techno": "https://open.spotify.com/playlist/05cHhQckgaQbpUnX8Y4x4Y?si=a6a4027993a64735", 
    "street": "https://open.spotify.com/playlist/4yis9ivEH7GmqFUbD7wXnF?si=1dfef00526ef447a", 
    "hell": "https://open.spotify.com/playlist/1POIfUH8q2VeNEyzc9Vnw3?si=61eca11151d04022", 
    "low": "https://open.spotify.com/playlist/1VJ0LQKOIgmikcmmgeKa0G?si=06f8c79605fc4d07", 
    "rock": "https://open.spotify.com/playlist/3bsyUY58hIo3Dk8DwZzO7k?si=0db9f2497ef24c55", 
    "dubstep": "https://open.spotify.com/playlist/4gHFPaTimMG3hs7QebwBPf?si=0955da77c0d942f8", 
    "house": "https://open.spotify.com/playlist/1vgiVpzvjbDEoiH2SaEBUs?si=a019081e8d444c7a", 
    "techhouse": "https://open.spotify.com/playlist/2TJRSdRWfLzW90m652LyMM?si=a5cfd27467314ee4", 
    "hardpower": "https://open.spotify.com/playlist/7zXJJDj1BFewN6L7d4Fr7N?si=7222a7e81c574e91"
}
 

for ply in playlists:
    print(ply, playlists[ply])
    tracks = get_playlist_tracks("cd0add8713ce462f", playlists[ply])

    with open(f"playlists/{ply}.csv", 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Index", "Type", "Track Name", "Artists", "Duration", "Popularity", "Release Date"])
        for i, s in enumerate(tracks):
            track = s["track"]
            track_name = track["name"]
            artists = ", ".join([artist["name"] for artist in track["artists"]])
            track_type = track["type"]
            duration_ms = track["duration_ms"]
            popularity = track.get("popularity", "")
            release_date = track.get("album", {}).get("release_date", "")
            writer.writerow([i, track_type, track_name, artists, duration_ms, popularity, release_date])
