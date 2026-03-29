from pyngrok import ngrok
from dotenv import load_dotenv
import os

load_dotenv(r"C:\Users\shank\Desktop\pyPro\RAGS\.env")

ngrok.set_auth_token(os.getenv("ngrok_authtoken"))
public_url = ngrok.connect(8000)
print(f"Public URL: {public_url}")

input("Press Enter to stop the tunnel...")