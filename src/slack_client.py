import os
import requests
import json

class SlackClient:
    def __init__(self, webhook_url=None):
        self.webhook_url = webhook_url or os.getenv("SLACK_WEBHOOK_URL")
        # Optional: Log warning if not set, or fail? The user might not always want slack alerts.
        if not self.webhook_url:
            print("Warning: SLACK_WEBHOOK_URL is not set. Slack notifications will be skipped.")

    def send_alert(self, message):
        """
        Sends a message to Slack via Webhook.
        """
        if not self.webhook_url:
            return False

        payload = {"text": message}
        
        try:
            response = requests.post(
                self.webhook_url, 
                data=json.dumps(payload),
                headers={'Content-Type': 'application/json'}
            )
            if response.status_code != 200:
                print(f"Failed to send Slack alert. Status: {response.status_code}, Response: {response.text}")
                return False
            return True
        except Exception as e:
            print(f"Error sending Slack alert: {e}")
            return False
