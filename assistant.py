import speech_recognition as sr
import subprocess
import pyautogui
import pyttsx3
import sys
from playsound import playsound
import os
import time
from multiprocessing import Process, Event, Manager, Value 
import wikipedia
import datetime
import pywhatkit
import tkinter as tk

recognizer = sr.Recognizer()
recognizer.energy_threshold = 4000
recognizer.dynamic_energy_threshold = False
clave = "activar" #Puedes cambiar esta palabra clave por la que gustes siempre y cuando se encuentre en la base de datos del recognizer.
wikipedia.set_lang("es")
assistant = pyttsx3.init()
voices = assistant.getProperty('voices')
assistant.setProperty('voice', voices[2].id)

def ejecutar_comando(comando):
    global contact
    if "abrir spotify" in comando:
        os.system('SPOTIFY.exe')
        time.sleep(2)
        pyautogui.press('nexttrack')
    elif "enter" in comando:
        pyautogui.press('enter')
    elif "click" in comando: 
        pyautogui.click()
    elif "doble" in comando: 
        pyautogui.tripleClick()
    elif "borrar" in comando: 
        with pyautogui.hold('ctrl'):
            pyautogui.press('backspace')
    elif "pausa" in comando:
        pyautogui.press("playpause")
    elif "bajar" in comando:
        pyautogui.scroll(-1000)
    elif "subir" in comando:
        pyautogui.scroll(1000)
    elif "captura" in comando:
        im = pyautogui.screenshot('captura.png')
    elif "siguiente" in comando:
        pyautogui.press('nexttrack')
    elif "finalizar" in comando:
        assistant.say("finalizando programa")
        print("finalizando programa")
        assistant.runAndWait()
        AI.terminate()
        os._exit(0)
        
        
    elif "apagar" in comando: 
        subprocess.run("shutdown -s -t 20")
    elif "buscar" in comando:
        wiki(comando)
    elif "timer" in comando:
        timeout = comando.replace('timer', '')
        if("minutos" in timeout):
            timeout = timeout.replace('minutos', '')
            timeout = int(timeout) * 60
        elif("minuto" in timeout):
            timeout = timeout.replace('minuto', '')
            timeout = int(timeout) * 60
        elif("segundos" in timeout):
            timeout = timeout.replace('segundos', '')
            timeout = int(timeout)
        elif("segundo" in timeout):
            timeout = timeout.replace('segundo', '')
            timeout = int(timeout)
        elif("horas" in timeout):
            timeout = timeout.replace('horas', '')
            timeout = (int(timeout) * 60) * 60
        elif("hora" in timeout):
            timeout = timeout.replace('hora', '')
            timeout = (int(timeout) * 60) * 60
        recordatorio = Process(target=temporizador, args=(timeout,))
        recordatorio.start()  
    elif "reproduce" in comando:
        video = comando.replace('reproduce', '')
        assistant.say("Reproduciendo "+ video)
        assistant.runAndWait()
        pywhatkit.playonyt(video)
    elif "hora" in comando:
        tiempo()
    
    #elif "repetir" in comando:
    #    repetir(comandoaux)
    #elif "enviar mensaje a contact" in comando:
    #    mensaje = comando.replace("enviar mensaje a contact", "")
    #    pywhatkit.sendwhatmsg_instantly(contact, mensaje, tab_close=True)
    #    print("mensaje enviado.")
    else:
        pyautogui.write(comando)
        pyautogui.press('enter')



def tiempo():
    hora = datetime.datetime.now().strftime('%H:%M')
    assistant.say("Son las: "+hora)
    print('Son las '+hora)
    assistant.runAndWait()

def temporizador(timeout):
    say = ("te avisare cuando pasen", timeout, "segundos.")
    print("te avisare cuando pasen", timeout, "segundos.")
    assistant.say(say)
    assistant.runAndWait()
    time.sleep(timeout)
    say = ("ya terminaron los", timeout, "segundos.")
    print(say)
    assistant.say(say)
    assistant.runAndWait()

def showCommands():
    lista = ["Dime la hora", "Timer [...] segundos/minutos/horas", "Reproduce [...]", "Buscar [...]", "Apagar", "Finalizar", "Abrir [...]", "Captura", "Subir", "Bajar", "Borrar", "Enter", "Repetir"]
    lista.sort()
    GUICommand = tk.Tk()
    GUICommand.title("Lista de Comandos")
    GUICommand.geometry("400x400")
    print("Comandos disponibles:\n")
    #Muestra de etiquetas
    for comando in lista:
        text = tk.Label(GUICommand, text = comando, font = "Arial 16")
        text.pack()
        print("-"+comando)
    print("\n")
    GUICommand.mainloop()


def wiki(comando):
        search = comando.replace('buscar','')
        result = wikipedia.summary(search, sentences = 2)
        assistant.say(result)
        print(result)
        assistant.runAndWait()

def repetir(comandoaux):
    ejecutar_comando(comandoaux)

#Creación de la interfaz principal.
def interfaz():
        root = tk.Tk()
        root.title("Asistente Virtual")
        root.geometry("400x200")
        
        buttonFrame = tk.Frame(root)
        buttonFrame.columnconfigure(0,weight=1)
        buttonFrame.columnconfigure(1,weight=1)
        buttonFrame.columnconfigure(2,weight=1)

        buttonCommand = tk.Button(buttonFrame, text="COMANDOS", font=('Times New Roman', 18), bg="cyan", command=showCommands, cursor= "hand2")
        buttonPower = tk.Button(buttonFrame, text="APAGAR", font=('Times New Roman', 18),bg= "grey", command = lambda: ejecutar_comando("finalizar", ), cursor = "hand2")
        buttonRepetir = tk.Button(buttonFrame, text="REPETIR", font=('Times New Roman', 18), bg = "lightgreen", cursor = "hand2", command = lambda: ejecutar_comando(None))
        buttonCommand.grid(row=0, column=0, sticky=tk.W+tk.E)
        buttonPower.grid(row=0, column=1, sticky=tk.W+tk.E)
        buttonRepetir.grid(row=0, column=2, sticky=tk.W+tk.E)
        buttonFrame.pack()
        root.mainloop()

def escuchar_comandos():
    with sr.Microphone() as source:
        print("Esperando ordenes...")            
        recognizer.dynamic_energy_threshold = False
        recognizer.adjust_for_ambient_noise(source, duration= 0.2)
        audio = recognizer.listen(source) 
    try:
            comando = recognizer.recognize_google(audio, language = "es-ES").lower()
            print(f"comando reconocido: {comando}")
            ejecutar_comando(comando.lower())
    except sr.UnknownValueError:
            pass

def esperarEjecucion():
    while True:
        with sr.Microphone() as source:
            print("...")
            recognizer.adjust_for_ambient_noise(source, duration= 0.2)
            audio1 = recognizer.record(source, duration= 2)
            
        try:
                if(clave == recognizer.recognize_google(audio1, language = "es-ES")):
                    print("computadora escuchando")
                    playsound('sound.mp3')
                    escuchar_comandos()
        except sr.UnknownValueError:
                pass

if __name__ == '__main__':
        print("Iniciando asistente...")
        AI = Process(target=esperarEjecucion, args=())
        AI.start()
        interfaz()
