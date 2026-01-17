from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


driver = webdriver.Chrome()

try:
    driver.get("http://uitestingplayground.com/textinput")

    
    input_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "inputField"))
    )
    input_field.clear()  
    input_field.send_keys("SkyPro")

   
    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "button"))
    )
    button.click()

    
    updated_button_text = button.text

   
    print(updated_button_text)  

except TimeoutException:
    print("Элемент не найден или не стал доступным в отведённое время.")
except Exception as e:
    print(f"Произошла ошибка: {e}")

finally:
    driver.quit()