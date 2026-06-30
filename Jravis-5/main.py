from core.speech import speak
from core.listener import listen
from core.brain import ask_brain
from core.executor import execute_command

speak("Jarvis version five activated.")

while True:
    command = listen()

    if "hey jarvis" in command:

        command = command.replace("hey jarvis", "").strip()

        if command == "":
            speak("Yes?")
            command = listen()

        result = execute_command(command)

        if result:
            speak(result)
        else:
            speak("Thinking...")
            answer = ask_brain(command)
            speak(answer)
