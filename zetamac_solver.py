from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

try:
    driver.get("https://arithmetic.zetamac.com/")
    start_button = driver.find_element(By.XPATH, "//input[@type='submit'][@value='Start']")
    duration_select = driver.find_element(By.NAME, "duration")
    DURATION_SECONDS = 30 # 30, 60, 120, 300, 600
    seconds_option = duration_select.find_element(By.XPATH, f"//option[@value='{DURATION_SECONDS}']")
    seconds_option.click()
    start_button.click()


    parse_time = lambda t: int(t.split()[2])  # Extract number of seconds from "Seconds left: X"
    
    time_left = driver.find_element(By.CSS_SELECTOR, "span.left").text
    time_left = parse_time(time_left)
    end_time = time.time() + time_left

    while time.time() < end_time:
        answer_input = driver.find_element(By.CSS_SELECTOR, "input.answer")
        problem = driver.find_element(By.CSS_SELECTOR, "span.problem").text
        problem = problem.replace('×', '*').replace('÷', '//').replace('−', '-').replace('–', '-').replace('—', '-')
        try:
            answer = str(eval(problem))
        except Exception as e:
            print(f"Error evaluating problem '{problem}': {e}")
            answer = ''
        
        answer_input.send_keys(answer)
        print(f"Solved: {problem} = {answer}")
        time_left = driver.find_element(By.CSS_SELECTOR, "span.left").text
        time_left = parse_time(time_left)
finally:
    print_score = driver.find_element(By.CSS_SELECTOR, "span.correct").text
    print(print_score)
    driver.quit()