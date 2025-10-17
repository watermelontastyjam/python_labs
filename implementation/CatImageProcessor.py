import functools
import os
import time
import urllib.request
from implementation import CatImage
import requests
from PIL import Image

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('api_key')
OUTPUT_IMAGE = 'images/'


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        st_time = time.time()
        func(*args, **kwargs)
        end_time = time.time()
        print(f'{end_time - st_time}s time of work of {func.__name__}')
        if(func.__name__ == '_save_image'):
            return func(*args,**kwargs)
    return wrapper

class CatImageProcessor:
    def __init__(self):
        self.__api = API_KEY
        self._limit = 2
        self.list_of_cat_images = []

    @timer
    def _save_image(self, identification, name, url):
        img_output = f"{OUTPUT_IMAGE}{identification}_{name}.jpg"
        p = requests.get(url)
        with open(img_output, "wb") as out:
            out.write(p.content)
        return img_output

    @timer
    def _process_request(self, request):
        breed_info = request.json()
        for i in range(self._limit):
            cat_name = breed_info[i]['breeds'][0]['name']
            output_url = self._save_image(i, name=cat_name, url=breed_info[i]['url'])

            self.list_of_cat_images.append(CatImage.CatImage(cat_name,output_url))

    @timer
    def download_image(self):
        params = {'api_key': API_KEY, 'limit': self._limit, 'has_breeds': 1}
        url = 'https://api.thecatapi.com/v1/images/search?'

        get_request = requests.get(url, params)

        self._process_request(get_request)

    @timer
    def process_image(self):
        for i in range(len(self.list_of_cat_images)):
            self.list_of_cat_images[i]._convolution()
