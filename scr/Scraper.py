import requests
import csv
from bs4 import BeautifulSoup
from datetime import datetime
from logger_config import setup_logger


logger = setup_logger()


def get_html(url):
    """
    Отправляет GET-запрос на указанный URL
    и возвращает HTML страницы.
    """
    try:
        logger.info(f"Отправка запроса к {url}")
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        logger.info("Страница успешно получена")
        return response.text
    except requests.RequestException as e:
        logger.error(f"Ошибка при получении HTML: {e}")
        raise


def parse_news(html, limit=20):
    """
    Парсит HTML страницы и извлекает данные о новостях.
    """
    logger.info("Начало парсинга новостей")

    soup = BeautifulSoup(html, "html.parser")
    articles = soup.find_all("article")[:limit]

    news_data = []

    for article in articles:
        try:
            title_tag = article.find("h2")
            link_tag = title_tag.find("a") if title_tag else None
            time_tag = article.find("time")

            if title_tag and link_tag and time_tag:
                news = {
                    "title": link_tag.text.strip(),
                    "link": link_tag["href"],
                    "published_at": time_tag["datetime"],
                    "parsed_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                news_data.append(news)

        except Exception as e:
            logger.warning(f"Ошибка при обработке статьи: {e}")

    logger.info(f"Успешно выведено {len(news_data)} новостей")
    return news_data


def save_to_csv(data, filename):
    """
    Сохраняет новости в CSV файл.
    """
    try:
        logger.info(f"Сохранение данных в {filename}")

        fieldnames = ["title", "link", "published_at", "parsed_at"]

        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)

        logger.info("Данные успешно сохранены")

    except Exception as e:
        logger.error(f"Ошибка при сохранении CSV: {e}")
        raise


def main():
    """
    Основная функция проекта
    """
    logger.info("Запуск scraper.py")

    url = "https://habr.com/ru/all/"
    html = get_html(url)
    news = parse_news(html, limit=20)
    save_to_csv(news, "../data/habr_news.csv")

    logger.info("Scraper завершил работу успешно")


if __name__ == "__main__":
    main()