# -*- coding: utf-8 -*-
r"""
Диагностика: открывает ключевые страницы магазина и выгружает реальную
разметку (id/name полей, кнопки) в файл inspect_output.txt.
Запуск:  .\.venv\Scripts\python.exe inspect_site.py
"""
import sys

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

BASE = "http://localhost:8080"
OUT = []


def log(msg=""):
    print(msg)
    OUT.append(str(msg))


def dump_inputs(driver):
    for el in driver.find_elements(By.TAG_NAME, "input"):
        log(f"    input  id={el.get_attribute('id')!r:30} "
            f"name={el.get_attribute('name')!r:20} type={el.get_attribute('type')!r}")
    for el in driver.find_elements(By.TAG_NAME, "button"):
        log(f"    button id={el.get_attribute('id')!r:30} "
            f"text={el.text!r:25} formaction={el.get_attribute('formaction')!r}")
    for el in driver.find_elements(By.TAG_NAME, "select"):
        log(f"    select id={el.get_attribute('id')!r:30} name={el.get_attribute('name')!r}")


def main():
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-extensions")
    options.add_argument("--remote-allow-origins=*")
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    try:
        pages = {
            "HOME": f"{BASE}/",
            "REGISTER": f"{BASE}/index.php?route=account/register",
            "LOGIN": f"{BASE}/index.php?route=account/login",
            "SEARCH": f"{BASE}/index.php?route=product/search&search=MacBook",
            "CONTACT": f"{BASE}/index.php?route=information/contact",
        }
        for name, url in pages.items():
            driver.get(url)
            log("\n" + "=" * 70)
            log(f"[{name}] {url}")
            log(f"  title   : {driver.title!r}")
            log(f"  cur_url : {driver.current_url!r}")
            h1 = driver.find_elements(By.CSS_SELECTOR, "#content h1")
            log(f"  h1      : {[e.text for e in h1]!r}")
            if name in ("REGISTER", "LOGIN", "SEARCH"):
                dump_inputs(driver)
            if name == "SEARCH":
                prods = driver.find_elements(By.CSS_SELECTOR, ".product-thumb")
                log(f"  product-thumb count: {len(prods)}")
    finally:
        driver.quit()
        with open("inspect_output.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(OUT))
        print("\nСохранено в inspect_output.txt")


if __name__ == "__main__":
    sys.exit(main())
