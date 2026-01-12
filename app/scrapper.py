import stealth_requests as requests
from bs4 import BeautifulSoup
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Scrapper:

    def __init__(self):
        self.headers = {
            "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
            "accept-language": "pt-BR,pt;q=0.6",
            "cache-control": "no-cache",
            "pragma": "no-cache",
            "priority": "u=0, i",
            "sec-ch-ua": '"Brave";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
            "sec-fetch-dest": "document",
            "sec-fetch-mode": "navigate",
            "sec-fetch-site": "none",
            "sec-fetch-user": "?1",
            "sec-gpc": "1",
            "upgrade-insecure-requests": "1",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
        }

    def consultar_placa(self, placa):
        response = requests.get(f'https://placafipe.com/placa/{placa}', headers=self.headers)
        page_html_data = response.text
        soup = BeautifulSoup(page_html_data, 'html.parser')
        
        fipe_logo = soup.find('h2', {'class': 'fipeLogoBrandName'}).find('img').get('src')
        
        vehicle_info_table = soup.find('table', {'class': 'fipeTablePriceDetail'})
        vehicle_info_table_rows = vehicle_info_table.find_all('tr')
        vehicle_info_table_data = {}
        
        for row in vehicle_info_table_rows:
            row_info = row.find_all('td')
            label = row_info[0].text.strip().replace(":", "").lower()
            value = row_info[1].text.strip()
            vehicle_info_table_data[label] = value
            
        fipe_logo = fipe_logo.replace("placeholder", vehicle_info_table_data['marca'].lower())
        price_info_table = soup.find('table', {'class': 'fipe-desktop'})
        price_info_table_rows = price_info_table.find_all('tr')
        price_info_table_data = []
        
        for row in price_info_table_rows:
            row_info = row.find_all('td')
            code_column = row_info[0].text.strip()
            model_column = row_info[1].text.strip()
            price_column = row_info[2].text.strip()
            
            if code_column == "Código FIPE":
                continue
            
            price_info_table_data.append({
                'code': code_column,
                'model': model_column,
                'price': price_column
            })
            
        response = {
            'brand_logo': fipe_logo,
            'vehicle_info': vehicle_info_table_data,
            'prices': price_info_table_data
        }
        return response

