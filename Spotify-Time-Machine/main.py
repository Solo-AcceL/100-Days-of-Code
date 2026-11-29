import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os

user_date = input("Which year would you like to travel to? Type the date in this format - YYYY-MM-DD :")

billboard_url = f"https://www.billboard.com/charts/hot-100/{user_date}/"

response = requests.get(billboard_url)
web_data = response.text

soup = BeautifulSoup(web_data, "html.parser")
top_songs = soup.find_all("h3", class_="a-no-trucate")

song_names = [song.getText().replace('\n', '') for song in top_songs]

print(song_names)

scope = "playlist-modify-private"
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id="0384e6bbc7624d6bb98b7ce42480ea3a",
                                               client_secret="02b49e7f09594cfe9a3eae2788163ad6",
                                               redirect_uri="http://example.com",
                                               scope=scope,
                                               show_dialog=True,
                                               cache_path="token.txt"))

user_id = sp.current_user()["id"]

song_uris = []
year = user_date.split("-")[0]
for song in song_names:
    result = sp.search(q=f"track:{song} year:{year}", type="track")
    try:
        uri = result["tracks"]["items"][0]["uri"]
        song_uris.append(uri)
    except IndexError:
        print(f"{song} is not available. Skipped it!!")

playlist_id = sp.user_playlist_create(user=user_id,
                                      name=f"{user_date} BillBoard 100",
                                      public=False,
                                      description="My Nostalgic Tracks")

sp.playlist_add_items(playlist_id=playlist_id["id"],
                      items=song_uris)