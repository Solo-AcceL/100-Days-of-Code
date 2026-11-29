from bs4 import BeautifulSoup
import requests

response = requests.get("https://web.archive.org/web/20200518073855/https:"
                        "//www.empireonline.com/movies/features/best-movies-2/")

scraping_data = response.text

soup = BeautifulSoup(scraping_data, "html.parser")

movies = soup.find_all("h3", class_="title")
# movie = soup.find(name="h3", class_="title")

movie_list = []

for name in movies:
    text = name.getText()
    movie_list.append(text)

og_movie_list = movie_list[::-1]

# print(og_movie_list)

with open("movies.txt", mode="a", encoding="utf8") as f:
    for movie in og_movie_list:
        f.write(movie + "\n")