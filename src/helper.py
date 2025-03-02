import re

def extract_entity(uri):
    print(uri)
    return re.split(r'[/#]', uri)[-1].replace("_", " ")
