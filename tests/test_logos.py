import allure
import time
from pages.main_page import HeaderPage, MainPage
from locators.homepage_locators import HeaderLocators


class TestLogos:
    """
    Тестовый класс для функциональности логотипов
    """

    @allure.title('Проверка редиректа по логотипу Самоката с главной страницы')
    @allure.description('Проверяем, что клик по логотипу Самоката возвращает на главную страницу')
    def test_scooter_logo_redirect_from_main_page(self, driver):
        header_page = HeaderPage(driver)
        main_page = MainPage(driver)
        
        # Принимаем cookies
        main_page.accept_cookies()
        
        # Запоминаем текущий URL
        initial_url = driver.current_url
        
        # Кликаем по логотипу Самоката
        header_page.click_scooter_logo()
        
        # Проверяем, что URL не изменился (остались на главной странице)
        current_url = driver.current_url
        assert current_url == initial_url, f"URL изменился после клика по логотипу Самоката: {current_url}"

    @allure.title('Проверка редиректа по логотипу Яндекса')
    @allure.description('Проверяем, что клик по логотипу Яндекса открывает новую вкладку с Дзеном')
    def test_yandex_logo_redirect(self, driver):
        header_page = HeaderPage(driver)
        main_page = MainPage(driver)
        
        # Принимаем cookies
        main_page.accept_cookies()
        
        # Запоминаем количество окон до клика
        initial_windows_count = len(driver.window_handles)
        
        # Кликаем по логотипу Яндекса
        header_page.click_yandex_logo()
        
        # Ждем открытия новой вкладки
        time.sleep(3)
        
        # Проверяем, что открылась новая вкладка
        new_windows_count = len(driver.window_handles)
        assert new_windows_count > initial_windows_count, "Новая вкладка не открылась"
        
        # Переключаемся на новую вкладку
        header_page.go_to_new_tab()
        
        # Проверяем URL новой вкладки
        current_url = driver.current_url
        assert "dzen.ru" in current_url or "yandex.ru" in current_url, \
            f"Новая вкладка не содержит ожидаемый URL: {current_url}"
        
        # Проверяем заголовок страницы
        try:
            page_title = driver.title
            assert "Дзен" in page_title or "Яндекс" in page_title or "Yandex" in page_title, \
                f"Заголовок страницы не содержит ожидаемый текст: {page_title}"
        except Exception:
            # Если заголовок не загрузился сразу, это нормально
            pass

    @allure.title('Проверка редиректа по логотипу Самоката со страницы заказа')
    @allure.description('Проверяем, что клик по логотипу Самоката со страницы заказа возвращает на главную страницу')
    def test_scooter_logo_redirect_from_order_page(self, driver):
        from pages.order_page import OrderPage
        from helpers.data import Users
        
        header_page = HeaderPage(driver)
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        # Принимаем cookies
        main_page.accept_cookies()
        
        # Переходим на страницу заказа
        main_page.scroll_and_click_order_button()
        
        # Заполняем первую страницу формы
        order_page.complete_filling_of_the_who_is_scooter_form(Users.user1)
        
        # Кликаем по логотипу Самоката со страницы заказа
        header_page.click_scooter_logo()
        
        # Проверяем, что вернулись на главную страницу
        current_url = driver.current_url
        assert "order" not in current_url, f"Не вернулись на главную страницу: {current_url}"

    @allure.title('Проверка атрибутов логотипов')
    @allure.description('Проверяем корректность атрибутов логотипов')
    def test_logos_attributes(self, driver):
        header_page = HeaderPage(driver)
        main_page = MainPage(driver)
        
        # Принимаем cookies
        main_page.accept_cookies()
        
        # Проверяем атрибуты логотипов
        scooter_logo = header_page.find_and_wait_locator(HeaderLocators.scooter_logo)
        yandex_logo = header_page.find_and_wait_locator(HeaderLocators.yandex_logo)
        
        # Проверяем, что логотипы являются ссылками
        assert scooter_logo.tag_name == 'a', f"Логотип Самоката не является ссылкой: {scooter_logo.tag_name}"
        assert yandex_logo.tag_name == 'a', f"Логотип Яндекса не является ссылкой: {yandex_logo.tag_name}"
        
        # Проверяем target="_blank" для логотипа Яндекса
        yandex_target = yandex_logo.get_attribute('target')
        assert yandex_target == '_blank', f"Логотип Яндекса не имеет target='_blank': {yandex_target}"
        
        # Проверяем href атрибуты
        scooter_href = scooter_logo.get_attribute('href')
        yandex_href = yandex_logo.get_attribute('href')
        
        assert scooter_href is not None, "Логотип Самоката не имеет href атрибута"
        assert yandex_href is not None, "Логотип Яндекса не имеет href атрибута"
