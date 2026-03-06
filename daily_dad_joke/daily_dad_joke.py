from plugins.base_plugin.base_plugin import BasePlugin
from utils.app_utils import resolve_path
from PIL import Image, ImageDraw, ImageFont
from utils.image_utils import resize_image
from io import BytesIO
from datetime import datetime
import requests
import logging
import textwrap
import os
from datetime import datetime

logger = logging.getLogger(__name__)

def get_dad_joke():
    response = requests.get(
        "https://icanhazdadjoke.com/",
        headers={"Accept": "application/json"},
        timeout=5,
    )
    response.raise_for_status()
    return response.json()["joke"]

def format_today():
    today = datetime.today()

    day = today.day

    # Determine ordinal suffix
    if 11 <= day <= 13:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")

    return today.strftime(f"%A {day}{suffix}, %Y")

class DadJoke(BasePlugin):
    def generate_image(self, settings, device_config):
        title = format_today()
        try:
            dad_joke_response = get_dad_joke()
        except Exception as e:
            logger.error(f"Failed to get dad joke: {str(e)}")
            raise RuntimeError(f"Dad joke request failure, please check logs. Error: {str(e)}")

        dimensions = device_config.get_resolution()
        if device_config.get_config("orientation") == "vertical":
            dimensions = dimensions[::-1]

        image_template_params = {
            "title": title,
            "content": dad_joke_response,
            "plugin_settings": settings
        }
        
        image = self.render_image(dimensions, "daily_dad_joke.html", "daily_dad_joke.css", image_template_params)

        return image 

