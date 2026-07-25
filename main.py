import requests

def send_promotional_message(phone_number, message):
    url = "https://karibu.briq.tz/v1/message/send-instant"

    headers = {
        "X-API-key":"ZvOuXoMKyc5oVf5SlEM9-1-x_3AdWDQGZ63Jiykw9Q0",
        "Content-Type": "application/json"
    }

    payload = {
        "content": message,
        "recipients": [f"{phone_number}"],
        "sender_id": "SMART ROUTE",
    }

    try:
        response = requests.post(url=url, json=payload, headers=headers)
        response.raise_for_status()
        print("Promotional message sent successfully.", response.json())
    except requests.exceptions.RequestException as e:
        print("Failed to send promotional message:", e)