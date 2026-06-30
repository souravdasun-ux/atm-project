from modules.apps_control import open_app
from modules.web_search import search_web

def execute_command(command):

    result = open_app(command)
    if result:
        return result

    result = search_web(command)
    if result:
        return result

    return None
