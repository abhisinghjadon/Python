'''
Concept: OOP 
Q10. Mini Project – OOP Chat System 
Letʼs create a Chat System using OOPs concepts. We have to create classes: 
• User
•Message  
•ChatRoom 
And we have to implement functions: 
• sending messages 
• viewing chat history 
• user joining and leaving the chatroom
'''
class Message:
    total = 0

    def __init__(self, sender, content):
        Message.total += 1
        self.id = Message.total
        self.sender = sender
        self.content = content

    def __str__(self):
        return f"[{self.id}] {self.sender}: {self.content}"


class User:
    def __init__(self, username):
        self.username = username
        self.chatroom = None

    def join(self, chatroom):
        if self.chatroom:
            print(f"{self.username} is already in a chatroom.")
        else:
            self.chatroom = chatroom
            chatroom.add(self)

    def disconnect(self):
        if not self.chatroom:
            print(f"{self.username} is not in any chatroom.")
        else:
            self.chatroom.remove(self)
            self.chatroom = None

    def send_mess(self, content):
        if not self.chatroom:
            print(f"{self.username} is not in a chatroom. Join first!")
        else:
            self.chatroom.message(self.username, content)


class ChatRoom:
    def __init__(self, name="General"):
        self.name = name
        self.users = []
        self.mess = []

    def add(self, user):
        self.users.append(user)
        print(f"{user.username} joined {self.name}.")

    def remove(self, user):
        self.users.remove(user)
        print(f"{user.username} left {self.name}.")

    def message(self, username, content):
        mess = Message(username, content)
        self.mess.append(mess)

    def history(self):
        print(f"\n--- {self.name} Chat History ---")
        for m in self.mess:
            print(m)


room = ChatRoom("Python")
u1 = User("Abhishek")
u2 = User("Mohit")

u1.join(room)
u2.join(room)
u1.send_mess("Hello everyone!")
u2.send_mess("Hi Abhishek!")
room.history()
u1.disconnect()