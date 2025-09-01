import requests
from PIL import Image
from io import BytesIO
from config_5 import HF_READ_APIKEY

API_URL = 'httpls://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers'

def generate_image_from_text(prompt: str) -> Image.Image:
    headers = {"Authorization": f"Bearer {HF_READ_APIKEY}"}
    payload = {'inputs': prompt}
    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        
        if 'image' in response.headers.get('Content-Type',"):
            image = Image.open(BytesIO(response.content))
            return image
        else:
            raise Exception('The response is not an image.It might be an error image')
    except requests.exceptions.RequestException as e:
        raise Exception(f'Request Failed {e}')
        
def main():
    print("Welcome to Text-to-Image generator!")
    print("Type 'exit' to quit the program")
    while True:
        prompt = input("Enter a description of an image you want to create:\n").strip()
        if prompt.lower() == 'exit':
            print('Goodbye')
            break
        print("\nGenerating Image....\n")
        try:
            image = generate_image_from_text(prompt)
            image.show()
            save_option = input("Do you want to save this image(yes/no)").strip().lower()
            if save_option == "yes":
                file_name = input("Enter a name for the image file (without extension): ").strip() or generated_image
                file_name = "".join(c for c in file_name if c.isalnum() or c in ('_','-')).rstrip()
                image.save(f"{file_name}.png")
                print(f"Image saved as {file_name}.png\n")
        except Exception as e:
            print(f"An error occured: {e}\n")
            
        print("-" * 80 + "\n")    
        
                                           
                                           