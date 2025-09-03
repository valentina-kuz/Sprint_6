from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    """
    Базовый класс для всех страниц с общими методами
    """
    
    def __init__(self, driver):
        self.driver = driver

    def wait_until_visible(self, locator, timeout=10):
        """
        Ожидание видимости элемента
        """
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_until_present(self, locator, timeout=10):
        """
        Ожидание присутствия элемента в DOM
        """
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def get_current_url(self):
        """
        Получение текущего URL страницы
        """
        return self.driver.current_url

    def find_and_wait_locator(self, locator):
        """
        Поиск и ожидание элемента
        """
        return self.wait_until_visible(locator, timeout=10)

    def click_button(self, locator):
        """
        Клик по элементу с fallback на JavaScript
        """
        element = self.find_and_wait_locator(locator)
        try:
            element.click()
        except Exception:
            # Если обычный клик не работает, используем JavaScript
            self.driver.execute_script("arguments[0].click();", element)

    def send_keys_to_field(self, locator, text):
        """
        Ввод текста в поле с предварительной очисткой
        """
        element = self.find_and_wait_locator(locator)
        # Очищаем поле перед вводом
        element.clear()
        # Вводим текст
        element.send_keys(text)

    def get_text_locator(self, locator):
        """
        Получение текста элемента
        """
        return self.find_and_wait_locator(locator).text

    def scroll_to_locator(self, locator):
        """
        Скролл к элементу с центрированием
        """
        element = self.find_and_wait_locator(locator)
        # Скролл с отступом, чтобы элемент был виден и не перекрывался
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", element)
        # Дополнительный скролл вверх для избежания перекрытия изображением
        self.driver.execute_script("window.scrollBy(0, -100);")
        # Небольшая пауза для завершения анимации
        import time
        time.sleep(0.5)

    def go_to_new_tab(self):
        """
        Переключение на новую вкладку
        """
        self.driver.switch_to.window(self.driver.window_handles[1])

    def check_element(self, locator):
        """
        Проверка отображения элемента
        """
        return self.find_and_wait_locator(locator).is_displayed()
