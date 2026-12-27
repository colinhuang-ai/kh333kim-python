# blueprint of Song class with title and length attributes
class Song:
    title: str
    length: int

    # constructor with title and length attributes
    # title: string, name of the song
    # length: int, length of the song in second
    def __init__(self, title: str, length: int):
        self.title = title
        self.length = length

    # getter methods for title 
    def get_title(self):
        return self.title
    
    # getter methods for length
    def get_length(self):
        return self.length

    def print_song(self):
        print(f"Song name: {self.get_title()} - last for {self.get_length()} seconds")

# construct 1 song
song1 = Song(title="Happy new year", length=180)
title1 = song1.get_title()
print(f"Song title: {title1}")

# step 1: create a list of 3 songs
song_list = [
    Song(title="Prelude", length=100),
    Song(title="Happy", length=100),
    Song(title="Kachiusa", length=150),
    Song(title="ALoha", length=200),
    Song(title="My Kim golden", length=150),
]

# print all songs in the list
total_length = 0
for song in song_list:
    song.print_song()
    total_length += song.get_length()

print(f"Total length of all songs: {total_length} seconds")

# step 2: create album that construct from song_list,
# 1-  and has method to calculate total length of the album
# 2-  method to print song in album, each song 1 line with title and length
class Album:
    songs: list[Song]

    # constructor with songs list attribute
    def __init__(self, songs):
        self.songs = songs

    # method to calculate total length of the album
    def calculate_total_length(self):
        # loop through the list of songs and print each song's title and length
        total_length = 0
        for song in self.songs:
            total_length += song.get_length()

        return total_length

    # method to print song in album, each song 1 line with title and length
    def print_songs(self):
        # loop through the list of songs and print each song's title and length
        for song in self.songs:
            song.print_song()

# create 1 album with the list of songs
print("-------------------------------")
album_kim = Album(songs=song_list)
print(f"Total length of the album: {album_kim.calculate_total_length()} seconds")

print("Songs in the album:")
album_kim.print_songs()