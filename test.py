from playlist import (
    Song,
    SinglyLinkedPlaylist,
    DoublyLinkedPlaylist,
    CircularLinkedPlaylist,
)

song_a = Song(1, "A", "Artist One", "Album One", 180)
song_b = Song(2, "B", "Artist Two", "Album Two", 240)
song_c = Song(3, "C", "Artist Three", "Album Three", 200)

# testing singly linked playlist
print("Testing SinglyLinkedPlaylist")

singly = SinglyLinkedPlaylist()
assert singly.current_song() is None
assert singly.add_song(song_a)
assert singly.add_song(song_b)
assert singly.add_song(song_c)

assert singly.display_playlist() == [str(song_a), str(song_b), str(song_c)]
assert singly.total_duration() == 620
assert singly.search_song("b") == [song_b]

extra_song = Song(4, "D", "Artist D", "Album D", 60)
assert singly.insert_song(2, extra_song)
assert singly.remove_song(4)

assert singly.next_song() is song_b
assert singly.next_song() is song_c
assert singly.next_song() is song_c # should stay at the last song

# let's start with new playlist again
singly = SinglyLinkedPlaylist()
singly.add_song(song_a)
singly.add_song(song_b)
singly.add_song(song_c)
singly.next_song()
assert singly.remove_song(2)
assert singly.current_song() is song_c
assert singly.total_duration() == 380
singly.reverse_playlist()
assert singly.display_playlist() == [str(song_c), str(song_a)]
assert singly.current_song() is song_c
assert singly.tail.next is None

print("SinglyLinkedPlaylist tests passed.")

# testing doubly linked playlist
print("\nTesting DoublyLinkedPlaylist")

doubly = DoublyLinkedPlaylist()
assert doubly.current_song() is None
assert doubly.add_song(song_a)
assert doubly.add_song(song_b)
assert doubly.add_song(song_c)

assert doubly.display_playlist() == [str(song_a), str(song_b), str(song_c)]
assert doubly.total_duration() == 620
assert doubly.head.prev is None
assert doubly.tail.next is None

assert doubly.next_song() is song_b
assert doubly.previous_song() is song_a
assert doubly.previous_song() is song_a # should stay at the first song

assert doubly.insert_song(1, extra_song)
assert doubly.remove_song(4)

doubly = DoublyLinkedPlaylist()
doubly.add_song(song_a)
doubly.add_song(song_b)
doubly.add_song(song_c)
doubly.next_song()
doubly.remove_song(2)
assert doubly.current_song() is song_c
assert doubly.total_duration() == 380
doubly.reverse_playlist()
assert doubly.display_playlist() == [str(song_c), str(song_a)]
assert doubly.current_song() is song_c
assert doubly.head.prev is None
assert doubly.tail.next is None

print("DoublyLinkedPlaylist tests passed.")

# testing circular linked playlist
print("\nTesting CircularLinkedPlaylist")

circular = CircularLinkedPlaylist()
assert circular.current_song() is None
assert circular.add_song(song_a)
assert circular.add_song(song_b)
assert circular.add_song(song_c)

assert circular.display_playlist() == [str(song_a), str(song_b), str(song_c)]
assert circular.total_duration() == 620
assert circular.tail.next is circular.head

assert circular.next_song() is song_b
assert circular.next_song() is song_c
assert circular.next_song() is song_a # should loop back

assert circular.insert_song(1, extra_song)
assert circular.remove_song(4)

circular.next_song()
assert circular.remove_song(2)
assert circular.current_song() is song_c
assert circular.total_duration() == 380

circular.reverse_playlist()
assert circular.display_playlist() == [str(song_c), str(song_a)]
assert circular.current_song() is song_c
assert circular.tail.next is circular.head

node = circular.head
node = node.next
node = node.next
assert node is circular.head

print("CircularLinkedPlaylist tests passed.")

print("\nAll tests passed successfully.")