from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
from dotenv import load_dotenv
import os

load_dotenv()

driver = webdriver.Chrome()

wait = WebDriverWait(driver, 4)

driver.get("https://yourmatchamood.myshopify.com")

# open search
wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "icon-search"))).click()

name = os.getenv("PRODUCT_NAME")
wait.until(EC.presence_of_element_located((By.NAME, "q"))).send_keys(name + Keys.ENTER)

# open product
matcha_id = os.getenv("PRODUCT_ID")
wait.until(EC.element_to_be_clickable((By.ID, matcha_id))).click()

# go to checkout
wait.until(EC.element_to_be_clickable((By.TAG_NAME, "shopify-buy-it-now-button"))).click()

# helper to fill a field by ID
def fill(field_name, text):
    el = wait.until(EC.element_to_be_clickable((By.NAME, field_name)))
    el.send_keys(text)

fill("email", os.getenv("EMAIL")) 
fill("firstName", os.getenv("FIRSTNAME"))  
fill("lastName", os.getenv("LASTNAME"))   
fill("address1", os.getenv("ADDRESS1"))         
fill("address2", os.getenv("ADDRESS2"))        
fill("postalCode",  os.getenv("POSTALCODE"))               
fill("city", os.getenv("CITY"))             
fill("phone", os.getenv("PHONE"))         

# uncomment this if you want to choose GCASH payment
# wait.until(EC.element_to_be_clickable((By.ID, "basic-customManualPayment-101981454574"))).click()
# radio = driver.find_element(By.CSS_SELECTOR, 'input[type="radio"][aria-label="GCash"]')
# radio.click()

sleep(10)

# uncomment this if you want to proceed to confirm order
# wait.until(EC.element_to_be_clickable((By.ID, "checkout-pay-button"))).click()
