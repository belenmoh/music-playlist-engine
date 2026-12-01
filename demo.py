from playlist import (
    Song,
    SinglyLinkedPlaylist,
    DoublyLinkedPlaylist,
    CircularLinkedPlaylist,
)

def print_playlist(name, playlist):
    print("\n" + name)
    for song in playlist.display_playlist():
        print(" -", song)
    print("Total duration:", playlist.total_duration(), "seconds")
    print("Current song:", playlist.current_song())


# Three sample songs
song_a = Song(1, "A", "Artist One", "Album One", 180)
song_b = Song(2, "B", "Artist Two", "Album Two", 240)
song_c = Song(3, "C", "Artist Three", "Album Three", 200)

# Singly linked playlist
singly = SinglyLinkedPlaylist()
singly.add_song(song_a)
singly.add_song(song_b)
singly.add_song(song_c)
print_playlist("SINGLY LINKED PLAYLIST", singly)

singly.next_song()
singly.next_song()
singly.next_song()
print("After trying to move past C:", singly.current_song())

# Doubly linked playlist
doubly = DoublyLinkedPlaylist()
doubly.add_song(song_a)
doubly.add_song(song_b)
doubly.add_song(song_c)
doubly.next_song()
print("\nDoubly: next song is", doubly.next_song())
print("Doubly: previous song is", doubly.previous_song())

# Circular singly linked playlist
circular = CircularSinglyLinkedPlaylist()
circular.add_song(song_a)
circular.add_song(song_b)
circular.add_song(song_c)
circular.next_song()
circular.next_song()
print("\nCircular: after C, next song is", circular.next_song())

# delete and reverse example using the doubly linked list
print("\nDELETE B, THEN REVERSE (doubly linked list)")
doubly.current = doubly.head.next
print("Before deleting B:", doubly.current_song())
doubly.remove_song(2)
print_playlist("After deleting B", doubly)
doubly.reverse_playlist()
print_playlist("After reversing", doubly)
