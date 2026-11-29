from bs4 import BeautifulSoup

with open("website.html", encoding="utf8") as f:
    content = f.read()

soup = BeautifulSoup(content, "html.parser")

# print(soup.title)
# print(soup.title.string)
#
# anchor_tags = soup.find_all(name="a")
# print(anchor_tags)
#
# for tag in anchor_tags:
#     print(tag.getText)
#     print(tag.get("href"))

heading = soup.find(name="h1", id="name")
print(heading.text)

headings = soup.find_all(class_='heading')
name = soup.select_one("#name")
heading_css = soup.select(".heading")