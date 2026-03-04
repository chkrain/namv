import os
import time
import schedule
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://planeta.fitness/clubs/kh-taktasha-24/raspisanie/"  
TARGET_HOUR = 16
TARGET_MINUTE = 0
MAX_ATTEMPTS = 30
RETRY_DELAY = 20

def book_volleyball():
    print(f"\n🚀 Старт в {datetime.now().strftime('%H:%M:%S')}")
    
    options = webdriver.ChromeOptions()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--window-size=1920,1080')
    
    driver = webdriver.Remote(
        command_executor='http://selenium:4444/wd/hub',
        options=options
    )
    
    try:
        driver.get(URL)
        print("🌐 Сайт загружен")
        time.sleep(3)
        
        for attempt in range(MAX_ATTEMPTS):
            print(f"\n📌 Попытка #{attempt + 1}")
            
            cells = driver.find_elements(By.CSS_SELECTOR, '.mf-schedule-cell')
            volleyball_cell = None
            
            for cell in cells:
                try:
                    title = cell.find_element(By.CSS_SELECTOR, '.mf-widget-cell-title div')
                    if 'Волейбол' in title.text:
                        volleyball_cell = cell
                        print("✅ Найден Волейбол")
                        break
                except:
                    continue
            
            if not volleyball_cell:
                print("❌ Волейбол не найден, обновляю...")
                driver.refresh()
                time.sleep(RETRY_DELAY)
                continue
            
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", volleyball_cell)
            time.sleep(1)
            
            preentry_btns = volleyball_cell.find_elements(By.CSS_SELECTOR, '.btn-preentry')
            
            if preentry_btns:
                print("✅ Кнопка предзаписи активна!")
                volleyball_cell.click()
                time.sleep(2)
                
                try:
                    book_btn = WebDriverWait(driver, 5).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, 'button.mf-preentry-btn-book'))
                    )
                    book_btn.click()
                    print("🎉 КЛИК НА ЗАПИСЬ ВЫПОЛНЕН!")
                    
                    time.sleep(2)
                    if "Отменить" in driver.page_source:
                        print("\n🎉🎉 УСПЕХ! ТЫ ЗАПИСАН!")
                        
                        driver.save_screenshot(f"/screenshots/success_{datetime.now().strftime('%H%M%S')}.png")
                        return True
                        
                except Exception as e:
                    print(f"⚠️ Ошибка при клике: {e}")
            else:
                print("⏳ Запись еще не открыта")
            
            time.sleep(RETRY_DELAY)
            driver.refresh()
        
        print("💔 Не удалось записаться")
        return False
        
    finally:
        driver.quit()

def wait_and_run():
    """Ждет нужного времени"""
    while True:
        now = datetime.now()
        if now.hour == TARGET_HOUR and now.minute == TARGET_MINUTE:
            print(f"⏰ Время {TARGET_HOUR}:{TARGET_MINUTE}! Поехали!")
            book_volleyball()
            break
        time.sleep(30)

if __name__ == "__main__":
    print("🐍 Бот запущен, жду времени...")
    wait_and_run()