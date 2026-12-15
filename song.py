class Song:
    """A song, plus library-wide statistics shared by every Song.

    Instance attributes describe one song (name, artist, genre).
    Class attributes describe the whole library and are updated by
    class methods each time a new Song is created.
    """

    # --- class attributes (shared by all songs) ---
    count = 0          # total number of songs created
    genres = []        # unique genres, e.g. ["Rap", "Pop"]
    artists = []       # unique artists, e.g. ["Jay Z", "Beyonce"]
    genre_count = {}   # songs per genre,  e.g. {"Rap": 5, "Rock": 1}
    artist_count = {}  # songs per artist, e.g. {"Beyonce": 17, "Jay Z": 40}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Every new song updates the library-wide statistics.
        # (Called on Song itself so all songs share one set of totals.)
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increase the total number of songs by one."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Record a genre the first time it is seen (no duplicates)."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Record an artist the first time they are seen (no duplicates)."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Add 1 to the genre's song total, starting at 1 for a new genre."""
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Add 1 to the artist's song total, starting at 1 for a new artist."""
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
