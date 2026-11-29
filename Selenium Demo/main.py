from selenium import webdriver

chrome_driver_path = "C:\Development\chromedriver.exe"

driver = webdriver.Chrome(executable_path=chrome_driver_path)

driver.get("https://www.python.org/")

# logo = driver.find_element_by_class_name("python-logo")
# print(logo.size)

# link = driver.find_element_by_css_selector(".documentation-widget a")
# print(link.get_attribute("href"))

# link2 = driver.find_element_by_xpath('//*[@id="site-map"]/div[2]/div/ul/li[3]/a')
# print(link2.get_attribute("href"))

dates = driver.find_elements_by_css_selector(".event-widget time")

names = driver.find_elements_by_css_selector(".event-widget li a")

events = {}
for i in range(len(names)):
    events[i] = {
        "Date": dates[i].text,
        "Name": names[i].text
    }
print(events)

driver.quit()