class Song:
    def __init__(self, song_id, title, artist, album, duration):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        if type(self.duration) is not int:
            raise TypeError("duration must be integer")
        elif self.duration < 0:
            raise ValueError("duration can't be negative")
        elif self.duration == 0:
            raise ValueError("duration can't be zero")
    def __str__(self):
       return f"{self.song_id} — {self.title} by {self.artist} ({self.duration}s)"