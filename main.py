"""
Jarvis AI - Kivy Mobile App Version
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from datetime import datetime
import webbrowser
import threading

class JarvisUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 10
        self.spacing = 10
        
        # Title
        title = Label(
            text='🤖 JARVIS AI',
            size_hint=(1, 0.1),
            font_size='24sp',
            bold=True
        )
        self.add_widget(title)
        
        # Chat history
        self.chat_history = TextInput(
            text='',
            readonly=True,
            size_hint=(1, 0.7),
            font_size='16sp'
        )
        self.add_widget(self.chat_history)
        
        # Input area
        input_layout = BoxLayout(size_hint=(1, 0.1), spacing=5)
        
        self.command_input = TextInput(
            text='',
            multiline=False,
            hint_text='Type command...',
            size_hint=(0.8, 1)
        )
        input_layout.add_widget(self.command_input)
        
        send_btn = Button(
            text='SEND',
            size_hint=(0.2, 1)
        )
        send_btn.bind(on_press=self.process_command)
        input_layout.add_widget(send_btn)
        
        self.add_widget(input_layout)
        
        # Welcome message
        self.add_message("🤖 Jarvis: Hello! How can I help you?")
    
    def add_message(self, message):
        current = self.chat_history.text
        self.chat_history.text = current + message + "\n"
    
    def process_command(self, instance):
        command = self.command_input.text.strip().lower()
        if not command:
            return
        
        self.add_message(f"👤 You: {command}")
        self.command_input.text = ''
        
        threading.Thread(target=self.execute_command, args=(command,)).start()
    
    def execute_command(self, command):
        import time
        time.sleep(0.5)
        
        if command in ['exit', 'quit', 'bye']:
            self.add_message("🤖 Jarvis: Goodbye! 👋")
        
        elif 'time' in command:
            now = datetime.now().strftime("%I:%M %p")
            self.add_message(f"🤖 Jarvis: {now}")
        
        elif 'date' in command:
            today = datetime.now().strftime("%B %d, %Y")
            self.add_message(f"🤖 Jarvis: {today}")
        
        elif 'search' in command:
            query = command.replace('search', '').strip()
            if query:
                self.add_message(f"🤖 Jarvis: Searching...")
                webbrowser.open(f"https://www.google.com/search?q={query}")
        
        elif 'note' in command:
            note = command.replace('note', '').strip()
            if note:
                with open('notes.txt', 'a') as f:
                    f.write(f"[{datetime.now()}] {note}\n")
                self.add_message("🤖 Jarvis: Note saved!")
        
        elif 'help' in command:
            help_text = """Commands:
- time : Show time
- date : Show date
- search [q] : Google search
- note [text] : Save note
- help : Show this"""
            self.add_message(f"🤖 Jarvis:\n{help_text}")
        
        else:
            self.add_message(f"🤖 Jarvis: Unknown command")


class JarvisApp(App):
    def build(self):
        return JarvisUI()


if __name__ == '__main__':
    JarvisApp().run()
