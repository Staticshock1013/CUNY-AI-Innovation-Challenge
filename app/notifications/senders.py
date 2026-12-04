from __future__ import annotations

from typing import Protocol


class SmsSender(Protocol):
    def send(self, notification) -> tuple[str, str]:
        ...


class SimulatedSmsSender:
    def send(self, notification) -> tuple[str, str]:
        return "SIMULATED", f"sim-{notification.id}"


class TwilioSmsSender:
    """Twilio-ready adapter; activate with SMS_PROVIDER=twilio and credentials."""

    def __init__(self, account_sid: str, auth_token: str, from_number: str):
        self.account_sid = account_sid
        self.auth_token = auth_token
        self.from_number = from_number

    def send(self, notification) -> tuple[str, str]:
        from twilio.rest import Client

        client = Client(self.account_sid, self.auth_token)
        message = client.messages.create(
            body=notification.body,
            from_=self.from_number,
            to=notification.user.notification_preference.phone,
        )
        return "SENT", message.sid


def sms_sender_for(config) -> SmsSender:
    provider = (config.get("SMS_PROVIDER") or "simulated").lower()
    if provider == "twilio":
        sid = config.get("TWILIO_ACCOUNT_SID")
        token = config.get("TWILIO_AUTH_TOKEN")
        number = config.get("TWILIO_FROM_NUMBER")
        if sid and token and number:
            return TwilioSmsSender(sid, token, number)
    return SimulatedSmsSender()
