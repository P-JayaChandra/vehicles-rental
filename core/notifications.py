"""Local notification queue adapter. No email/SMS API is required."""
from dataclasses import dataclass
from datetime import datetime,timezone

@dataclass
class Notification:
    recipient: str
    subject: str
    message: str
    created_at: str
    channel: str = "in-app"
    read: bool = False

class NotificationQueue:
    def __init__(self): self._items=[]
    def enqueue(self,recipient,subject,message):
        item=Notification(recipient,subject,message,datetime.now(timezone.utc).isoformat()); self._items.append(item); return item
    def unread(self,recipient): return [n for n in self._items if n.recipient==recipient and not n.read]
    def mark_read(self,notification): notification.read=True
