import json
from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync

class ChatConsumer(WebsocketConsumer):
    def connect(self):
        self.room_group_name = 'test'

        async_to_sync(self.channel_layer.group_add)(
            self.room_group_name,
            self.channel_name
        )

        self.accept()
   

    def receive(self, text_data):
        try:
            text_data_json = json.loads(text_data)
            message = text_data_json.get('message')
            message_type = text_data_json.get('type')

            # Only process if it's a chat message with content
            if message_type == 'chat_message' and message:
                async_to_sync(self.channel_layer.group_send)(
                    self.room_group_name,
                    {
                        'type':'chat_message', # This will call the chat_message method
                        'message':message
                    }
                )
        except json.JSONDecodeError:
            # Handle case where the data is not valid JSON
            print("Received non-JSON data")

    def chat_message(self, event):
        message = event['message']

        self.send(text_data=json.dumps({
            'type':'chat', # This is what the frontend is expecting
            'message':message
        }))