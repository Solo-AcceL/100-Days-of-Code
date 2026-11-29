from selenium import webdriver
import time

EMAIL = "y.vedant1502@gmail.com"
PASSWORD = "Sentinel1502"

chrome_driver_path = "C:/Development/chromedriver.exe"

driver = webdriver.Chrome(executable_path=chrome_driver_path)

driver.get("https://www.linkedin.com/jobs/search/?f_LF=f_AL&geoId="
           "102713980&keywords=python%20developer&location=India")

sign_in = driver.find_element_by_link_text("Sign in")
sign_in.click()

time.sleep(5)

email = driver.find_element_by_name("session_key")
email.send_keys(EMAIL)
password = driver.find_element_by_name("session_password")
password.send_keys(PASSWORD)
sign_in_btn = driver.find_element_by_xpath('//*[@id="organic-div"]/form/div[3]/button')
sign_in_btn.click()

time.sleep(5)

# job = driver.find_element_by_id("ember248")
# job.click()
#
# time.sleep(5)
#
# apply = driver.find_element_by_css_selector(".jobs-apply-button--top-card span")
# apply.click()
#
# next_btn1 = driver.find_element_by_css_selector(".ph5 div button")
# next_btn1.click()
#
# next_btn2 = driver.find_element_by_id("ember367")
# next_btn2.click()
#
# review_btn = driver.find_element_by_id("ember373")
# review_btn.click()

# driver.quit()