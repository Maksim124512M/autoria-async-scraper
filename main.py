import httpx
import bs4
import pandas as pd
import time
import asyncio

start_time = time.perf_counter()

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

cars_list = []

async def main():
    async with httpx.AsyncClient(headers=headers) as client:
        for page_index in range(150):
            print(f'Парсинг сторінки {page_index}...')
            try:
                response = await client.get(f'https://auto.ria.com/uk/search/?indexName=auto&page={page_index}')
                if response.status_code != 200:
                    continue
            except Exception as e:
                print(f'Щось пішло не так: {e}')

            soup = bs4.BeautifulSoup(response.text, 'html.parser')
            car_content = soup.find_all('div', class_='product-card-content')

            for car in car_content:
                try:
                    car_name = car.select_one('div.common-text.size-16-20.titleS.fw-bold.mb-4').get_text(strip=True)
                    car_price = car.select_one('span.common-text.titleM.c-green').get_text(strip=True)

                    all_spans = car.find_all('span', class_='common-text ellipsis-1 body')
                    car_mileage = all_spans[0].get_text(strip=False) if len(all_spans) > 3 else 'Не вказано'
                    car_type = all_spans[1].get_text(strip=False) if len(all_spans) > 3 else 'Не вказано'
                    car_fuel = all_spans[2].get_text(strip=False) if len(all_spans) > 3 else 'Не вказано'
                    car_city = all_spans[3].get_text(strip=False) if len(all_spans) > 3 else 'Не вказано'

                    cars_list.append({
                        'Назва авто': car_name,
                        'Ціна авто': car_price,
                        'Пробіг авто': car_mileage,
                        'Тип КПП': car_type,
                        'Тип палива': car_fuel,
                        'Місто': car_city,
                    })
                except Exception as e:
                    print(e)


    car_dataset = pd.DataFrame(cars_list)
    car_dataset.to_csv('cars.csv', encoding='utf-8-sig', sep=';')

    end_time = time.perf_counter()
    execution_time = end_time - start_time

    print(f'Час виконання програми: {execution_time:.6f}')

asyncio.run(main())