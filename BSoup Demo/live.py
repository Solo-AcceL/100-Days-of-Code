from bs4 import BeautifulSoup
import requests

response = requests.get("https://news.ycombinator.com/news")
site = response.text

soup = BeautifulSoup(site, "html.parser")
# print(soup.title)
#
# article = soup.find(name="a", class_="titlelink")
# print(article.text)
# print(article.get("href"))
#
# vote = soup.find(name="span", class_="score")
# print(vote.text)

articles = soup.find_all("a", class_="titlelink")
upvotes = soup.find_all("span", class_="score")

# article_dict = {}
# for article in articles:
#     article_dict[article.text] = article.get("href")
#
# print(article_dict)
text = []
link = []
for article in articles:
    t = article.text
    text.append(t)
    l = article.get("href")
    link.append(l)

votes = [int(vote.text.split()[0]) for vote in upvotes]

# print(text)
# print(link)
# print(votes)

max_vote = max(votes)
min_vote = min(votes)
min_vote_index = votes.index(min_vote)
max_vote_index = votes.index(max_vote)
# print(f"Article: {text[max_vote_index]}")
# print(f"Link: {link[max_vote_index]}")
# print(f"UpVotes: {votes[max_vote_index]}")

print(f"Article: {text[min_vote_index]}")
print(f"Link: {link[min_vote_index]}")
print(f"UpVotes: {votes[min_vote_index]}")


