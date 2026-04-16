def link_movie(title: str) -> str:
    search_title = title.lower().replace(" ", "+").replace("&", "and")
    return f'https://kinogo.bike/search/{search_title}'