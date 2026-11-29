from selenium import webdriver
from selenium.webdriver.common.keys import Keys

chrome_driver_path = "C:\Development\chromedriver.exe"

driver = webdriver.Chrome(executable_path=chrome_driver_path)

# driver.get("https://en.wikipedia.org/wiki/Main_Page")
driver.get("http://secure-retreat-92358.herokuapp.com/")

# num_articles = driver.find_element_by_css_selector("#articlecount a")
# print(num_articles.text)
# num_articles.click()

# all_portals = driver.find_element_by_link_text("All portals")
# all_portals.click()

# search = driver.find_element_by_name("search")
# search.send_keys("Python")
# search.send_keys(Keys.ENTER)

fname = driver.find_element_by_name("fName")
fname.send_keys("Light")
lname = driver.find_element_by_name("lName")
lname.send_keys("Yagami")
email = driver.find_element_by_name("email")
email.send_keys("akira.lighter@gmail.com")
button = driver.find_element_by_class_name("btn")
button.click()