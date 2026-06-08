# ------------------------------------------ artwork class ------------------------------------------
class Artwork:
    def __init__(self, image_link, title, desc, artist, creation_date):
        self.image = image_link
        self.title = title
        self.desc = desc
        self.artist = artist
        self.creation_date = creation_date