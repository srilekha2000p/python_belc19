from abc import ABC,abstractmethod

class NotificationService(ABC):
    @abstractmethod
    def send_notification(self, title: str, body: str):
        pass

class EmailNotificationService(NotificationService):
    def send_notification(self, title, body):
        print("Sending Email notification with Title: "+title+" and Body: "+body)

class SMSNotificationService(NotificationService):
    def send_notification(self, title, body):
        print("Sending SMS notification with Title: "+title+" and Body: "+body)

class PushNotificationService(NotificationService):
    def send_notification(self, title, body):
        print("Sending Push notification with Title: "+title+" and Body: "+body)

class Notifications:
    def __init__(self, notification: NotificationService, title: str, body: str):
        self.notification = notification
        self.title = title
        self.body = body
    
    def send_notification(self):
        self.notification.send_notification(self.title, self.body)


noti = Notifications(EmailNotificationService(), "This is an email notification title", "This is email notification body")
noti.send_notification()

noti = Notifications(PushNotificationService(), "This is an push notification title", "This is push notification body")
noti.send_notification()

noti = Notifications(SMSNotificationService(), "This is an sms notification title", "This is sms notification body")
noti.send_notification()