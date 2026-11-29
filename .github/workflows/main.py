# new_api_key = "41f48940919156e1c52ba66b0e6407f3"
#api_key = "e54f628b01bbe07e46f7565325a30132"
# BOT_TOKEN = "9257035577:AAE2bH-8-lV39toJ8aXE7OgvUfv_SjbE_Z0"
# CHAT_ID = "6388494475"

import requests
import os


OMW_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
api_key = os.environ.get("API_KEY")

weather_params = {
    "lat": -3.513800,
    "lon": 23.605190,
    "appid": api_key,
    "cnt": 4,
}
# OLD_BOT_TOKEN = "9257035577:AAE2bH-8-lV39toJ8aXE7OgvUfv_SjbE_Z0"
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

response = requests.get(OMW_Endpoint, params=weather_params)
response.raise_for_status()

weather_data = response.json()

# Check for rain
will_rain = False

for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]

    if int(condition_code) < 700:
        will_rain = True

if will_rain:
    message = "Bring an umbrella! Rain is expected. ☔"
else:
    message = "No rain expected today."

telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

telegram_params = {
    "chat_id": CHAT_ID,
    "text": message
}

telegram_response = requests.get(telegram_url,
                                 params=telegram_params
)
telegram_response.raise_for_status()

print(telegram_response.json())









#--------------------------OR------------------------------------------#

# import requests
#
# OMW_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
# api_key = "e54f628b01bbe07e46f7565325a30132"
#
# weather_params = {
#     "lat": -3.513800,
#     "lon": 23.605190,
#     "appid": api_key,
#     "cnt": 4,
# }
#
# BOT_TOKEN = "8839302239:AAGWmkMWgTlTim4A39_Bu4pfd2JFmtaN3p8"
# CHAT_ID = "6388494475"
#
#
# response = requests.get(OMW_Endpoint, params=weather_params)
# response.raise_for_status()
#
# weather_data = response.json()
#
# #Check for rain
# will_rain = False
# for hour_data in weather_data["list"]:
#     condition_code = hour_data["weather"][0]["id"]
#
#     if int(condition_code) < 700:
#         will_rain = True
#
# if will_rain:
#     message = "Bring an umbrella! Rain is expected. ☔"
#     telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
#
#     telegram_params = {
#         "chat_id": CHAT_ID,
#         "text": message
#     }
#     #print("Bring an umbrella!")
#
#     telegram_response = requests.get(telegram_url, params=telegram_params)
#     telegram_response.raise_for_status()
#
#     print(telegram_response.json())
# else:
#     message = "No rain expected today."
#     telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
#
#     telegram_params = {
#         "chat_id": CHAT_ID,
#         "text": message
#     }
#     # print("No rain expected today!")
#
#     telegram_response = requests.get(telegram_url, params=telegram_params)
#     telegram_response.raise_for_status()
#
#     print(telegram_response.json())
#
#
#
#
