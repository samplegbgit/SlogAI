import random
from utils.loader import load_templates

def generate_slogan(keyword):
    templates = load_templates("../templates/slogans.txt")
    template = random.choice(templates)
    return template.replace("{keyword}", keyword)