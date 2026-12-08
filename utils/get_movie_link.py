from urllib.parse import quote_plus

def link_movie(title: str) -> str:
    search_title = quote_plus(title.lower())
    return f'https://kinogo.dance/search/{search_title}'