import requests
import pandas as pd
import os
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def fetch_and_save_nav(scheme_code, fund_name, data_dir='data/raw/'):
    api_url = f"https://api.mfapi.in/mf/{scheme_code}"
    output_filename = os.path.join(data_dir, f"{fund_name.replace(' ', '_').replace('/', '_')}.csv")
    
    if not os.path.exists(data_dir):
        os.makedirs(data_dir, exist_ok=True)
        logging.info(f"Created directory: {data_dir}")
        
    logging.info(f"Fetching NAV data for {fund_name} (Scheme Code: {scheme_code}) from {api_url}")
    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data and 'data' in data and data['data']:
            df = pd.DataFrame(data['data'])
            df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y')
            df['nav'] = pd.to_numeric(df['nav'], errors='coerce')
            df = df.dropna(subset=['nav'])
            df = df.sort_values(by='date').reset_index(drop=True)
            df.to_csv(output_filename, index=False)
            logging.info(f"Successfully fetched and saved NAV for {fund_name} to {output_filename}")
            return True
        else:
            logging.warning(f"No data found in API response for {fund_name} (Scheme Code: {scheme_code})")
            return False
    except requests.exceptions.RequestException as e:
        logging.error(f"API request failed for {fund_name} (Scheme Code: {scheme_code}): {e}")
        return False
    except ValueError as e:
        logging.error(f"Failed to parse JSON response for {fund_name} (Scheme Code: {scheme_code}): {e}")
        return False
    except Exception as e:
        logging.error(f"An unexpected error occurred for {fund_name} (Scheme Code: {scheme_code}): {e}")
        return False

def fetch_multiple_funds(fund_list):
    logging.info("Starting fetching NAV data for multiple funds.")
    for fund in fund_list:
        fetch_and_save_nav(fund['scheme_code'], fund['fund_name'])
    logging.info("Finished fetching NAV data for multiple funds.")

if __name__ == '__main__':
    fetch_and_save_nav('125497', 'HDFC_Top_100_Direct')
    additional_funds = [
        {'scheme_code': '119551', 'fund_name': 'SBI_Bluechip'},
        {'scheme_code': '120503', 'fund_name': 'ICICI_Bluechip'},
        {'scheme_code': '118632', 'fund_name': 'Nippon_Large_Cap'},
        {'scheme_code': '119092', 'fund_name': 'Axis_Bluechip'},
        {'scheme_code': '120841', 'fund_name': 'Kotak_Bluechip'}
    ]
    fetch_multiple_funds(additional_funds)