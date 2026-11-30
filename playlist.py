class SingleNode:
    def __init__(self, song):
        self.song = song
        self.next = None

class DoubleNode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None

class CircularNode:
    def __init__(self, song):
        self.song = song
        self.next = None

# the data model for a song
class Song:
    def __init__(self,song_id, title, artist, album, duration):
        if type(song_id) is not int and not isinstance(song_id, str):
            raise TypeError("song_id must be an integer or string")
        if isinstance(song_id, str) and song_id.strip() == "":
            raise ValueError("song_id cannot be an empty string")
        if not isinstance(title, str) or title.strip() == "":
            raise ValueError("title must be a non-empty string")
        if not isinstance(artist, str) or artist.strip() == "":
            raise ValueError("artist must be a non-empty string")
        if not isinstance(album, str) or album.strip() == "":
            raise ValueError("album must be a non-empty string")
        if type(duration) is not int or duration <= 0:
            raise ValueError("duration must be a positive integer")
        
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

    def __str__(self):
        minutes = self.duration // 60
        seconds = self.duration % 60
        return f"{self.title} by {self.artist} ({minutes}:{seconds:02d})"