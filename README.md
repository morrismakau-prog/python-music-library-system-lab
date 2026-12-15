# Music Library System

A small Python class, `Song`, that represents a song and keeps library-wide
statistics for MusicTech Innovations' streaming service: how many songs exist,
which artists and genres they cover, and how many songs belong to each.

## Features

- Create a song with a name, artist and genre.
- See totals for the whole library through class attributes:
  `count`, `genres`, `artists`, `genre_count`, `artist_count`.
- Statistics update automatically every time a new `Song` is created.

## Installation

```bash
git clone https://github.com/morrismakau-prog/python-music-library-system-lab.git
cd python-music-library-system-lab
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install pytest
```

## Usage

```python
from song import Song

Song("99 Problems", "Jay Z", "Rap")
Song("Halo", "Beyonce", "Pop")
Song("Sara Smile", "Hall and Oates", "Pop")

Song.count          # 3
Song.genres         # ['Rap', 'Pop']
Song.artists        # ['Jay Z', 'Beyonce', 'Hall and Oates']
Song.genre_count    # {'Rap': 1, 'Pop': 2}
Song.artist_count   # {'Jay Z': 1, 'Beyonce': 1, 'Hall and Oates': 1}
```

## Design

| Class attribute | Meaning |
|---|---|
| `count` | total number of songs created |
| `genres` | unique genres (no duplicates) |
| `artists` | unique artists (no duplicates) |
| `genre_count` | number of songs per genre |
| `artist_count` | number of songs per artist |

| Class method | What it does |
|---|---|
| `add_song_to_count()` | adds 1 to `count` |
| `add_to_genres(genre)` | adds a genre if it is new |
| `add_to_artists(artist)` | adds an artist if they are new |
| `add_to_genre_count(genre)` | adds 1 to the genre's total (starts at 1) |
| `add_to_artists_count(artist)` | adds 1 to the artist's total (starts at 1) |

`__init__` calls all five methods, so the statistics stay correct automatically.

## Running the tests

```bash
python -m pytest
```

![All tests passing](docs/screenshot.png)

## Project structure

```
lib/song.py                 Song class
lib/testing/song_test.py    tests
pytest.ini                  puts the project root and lib/ on the import path
```
