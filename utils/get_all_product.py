from appium.webdriver.common.appiumby import By


def get_all_product(driver):
    items = []
    old_size = 0
    while True:
        containers = driver.find_elements(by=By.XPATH,
                                               value=f'//android.view.ViewGroup[@content-desc="test-Item"]')
        for container in containers:
            try:
                qty = container.find_element(By.XPATH,
                                             value=f".//*[@content-desc='test-Amount']/android.widget.TextView[1]").text
                name = container.find_element(By.XPATH,
                                              ".//*[@content-desc='test-Description']/android.widget.TextView[1]").text
                price = container.find_element(By.XPATH,
                                               ".//*[@content-desc='test-Price']/android.widget.TextView[1]").text
                item_dict = ({"name": name,
                              "price": float(price.replace('$', "")),
                              "qty": int(qty)
                              })
                if item_dict not in items:
                    items.append(item_dict)

            except:
                continue

        if old_size == len(items):
            break
        old_size = len(items)
        screen_size = driver.get_window_size()
        start_x = screen_size['width'] * 0.5
        start_y = screen_size['height'] * 0.8
        end_y = screen_size['height'] * 0.3
        driver.swipe(start_x, start_y, start_x, end_y, 800)
    return items