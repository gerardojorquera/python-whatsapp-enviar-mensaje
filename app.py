
import os
import pywhatkit
from dotenv import load_dotenv

load_dotenv()

pywhatkit.sendwhatmsg_instantly(os.getenv("TELEFONO_CONTACTO"), "Hello, this is a test message!")
#pywhatkit.sendwhatmsg(os.getenv("TELEFONO_CONTACTO"), "Hello, this is a test message!", 15, 30)  # Sends a message at 15:30
print("Mensaje enviado exitosamente!")