import requests
from artwork import Artwork

# ------------------------------------------ api handler class ------------------------------------------
class ApiHandler:
    def __init__(self):
        self.base_url = 'https://api.artic.edu/api/v1/'

    def get_image_link(self, image_id):
        image_link = f'https://www.artic.edu/iiif/2/{image_id}/full/843,/0/default.jpg'
        return image_link

    def get_artists(self):
        pass

    def get_artworks(self):
        api_url = self.base_url + 'artworks'
        response = requests.get(api_url)
        response_json = response.json()

        # create an artwork object for every artwork, return the collection of artworks
        artworks = []
        for artwork_data in response_json['data']:
            artwork = Artwork(
            image_link = self.get_image_link(artwork_data['image_id']),
            title = artwork_data['title'],
            desc = artwork_data['description'],
            artist = artwork_data['artist_title'],
            creation_date = artwork_data['date_display'],
            )
            artworks.append(artwork)

        return artworks