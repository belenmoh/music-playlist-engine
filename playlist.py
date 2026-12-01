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

    # Single linked playlist
    class SinglyLinkedPlaylist:
        def __init__(self):
            self.head = None
            self.tail = None
            self.current = None
            self.size = 0
            self.message = "Playlist is empty."

        def _node_at(self, position):
            node = self.head
            index = 0
            while index < position:
                node = node.next
                index += 1
            return node
        
        def _id_exists(self, song_id):
            node = self.head
            while node is not None:
                if node.song.song_id == song_id:
                    return True
                node = node.next
            return False

        def add_song(self, song):
            return self.insert_song(self.size, song)

        def insert_song(self, position, song):
            if type(position) is not int or position < 0 or position > self.size:
                self.message = "Invalid position."
                return False
            if (not isinstance(song, Song) or type(song.duration) is not int or song.duration <=0):
                self.message = "Invalid song."
                return False
            if self._id_exists(song.song_id):
                self.message = "Song ID already exists."
                return False

            new_node = SingleNode(song)

            if self.head is None:
                self.head = new_node
                self.tail = new_node
                self.current = new_node
            elif position == 0:
                new_node.next = self.head
                self.head = new_node
            elif position == self.size:
                self.tail.next = new_node
                self.tail = new_node
            else:
                prev_node = self._node_at(position - 1)
                new_node.next = prev_node.next
                prev_node.next = new_node

            self.size += 1
            self.message = "Song added successfully."
            return True

        def remove_song(self, song_id):
            prev_node = None
            node = self.head

            while node is not None and node.song.song_id != song_id:
                prev_node = node
                node = node.next

            if node is None:
                self.message = "Song not found."
                return False
            next_node = node.next

            if prev_node is None:
                self.head = next_node
            else:
                prev_node.next = next_node

            if node is self.tail:
                self.tail = prev_node

            if node is self.current:
                if next_node is not None:
                    self.current = next_node
                else:
                    self.current = prev_node

            node.next = None
            self.size -= 1

            if self.size == 0:
                self.head = None
                self.tail = None
                self.current = None

            self.message = "Song removed successfully."
            return True
        
        def search_song(self, title):
            found =[]
            node = self.head
            while node is not None:
                if node.song.title.lower() == title.lower():
                    found.append(node.song)
                node = node.next
            self.message = f"Found {len(found)} song(s) with title '{title}'."
            return found
        
        def current_song(self):
            if self.current is None:
                self.message = "Playlist is empty."
                return None
            return self.current.song

        def next_song(self):
            if self.current is None:
                self.message = "Playlist is empty."
                return None
            if self.current.next is None:
                self.message = "End of playlist reached."
                return self.current.song
            self.current = self.current.next
            self.message = "Moved to next song."
            return self.current.song

        def display_playlist(self):
            songs = []
            node = self.head
            while node is not None:
                songs.append(str(node.song))
                node = node.next
            return songs

        def total_duration(self):
            total = 0
            node = self.head
            while node is not None:
                total += node.song.duration
                node = node.next
            return total

        def reverse_playlist(self):
            prev_node = None
            node = self.head
            old_head = self.head

            while node is not None:
                next_node = node.next
                node.next = prev_node
                prev_node = node
                node = next_node

            self.head = prev_node
            self.tail = old_head
            self.message = "Playlist reversed successfully."

# Double linked playlist
class DoubleLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
        self.message = "Playlist is empty."

    def _node_at(self, position):
        node = self.head
        index = 0
        while index < position:
            node = node.next
            index += 1
        return node

    def _id_exists(self, song_id):
        node = self.head
        while node is not None:
            if node.song.song_id == song_id:
                return True
            node = node.next
        return False

    def add_song(self, song):
            return self.insert_song(self.size, song)
    
    def insert_song(self, position, song):
        if type(position) is not int or position < 0 or position > self.size:
            self.message = "Invalid position."
            return False
        if (not isinstance(song, Song) or type(song.duration) is not int or song.duration <=0):
            self.message = "Invalid song."
            return False
        if self._id_exists(song.song_id):
            self.message = "Song ID already exists."
            return False
    
        new_node = DoubleNode(song)
    
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        elif position == 0:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        elif position == self.size:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        else:
            prev_node = self._node_at(position - 1)
            next_node = prev_node.next
            new_node.prev = prev_node
            new_node.next = next_node
            prev_node.next = new_node
            next_node.prev = new_node
    
        self.size += 1
        self.message = "Song added successfully."
        return True
    
    def remove_song(self, song_id):
        node = self.head
    
        while node is not None and node.song.song_id != song_id:
            node = node.next
    
        if node is None:
            self.message = "Song not found."
            return False
        prev_node = node.prev
        next_node = node.next
    
        if prev_node is None:
            self.head = next_node
        else:
            prev_node.next = next_node
    
        if next_node is None:
            self.tail = prev_node
        else:
            next_node.prev = prev_node
    
        if node is self.current:
            if next_node is not None:
                self.current = next_node
            else:
                self.current = prev_node
    
        node.prev = None
        node.next = None
        self.size -= 1
    
        if self.size == 0:
            self.head = None
            self.tail = None
            self.current = None
    
        self.message = "Song removed successfully."
        return True

    def search_song(self, title):
        found = []
        node = self.head
        while node is not None:
            if node.song.title.lower() == title.lower():
                found.append(node.song)
            node = node.next
        self.message = f"Found {len(found)} song(s) with title '{title}'."
        return found

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            self.message = "Playlist is empty."
            return None
        if self.current.next is None:
            self.message = "End of playlist reached."
            return self.current.song
        self.current = self.current.next
        self.message = "Moved to next song."
        return self.current.song

    def previous_song(self):
        if self.current is None:
            self.message = "Playlist is empty."
            return None
        if self.current.prev is None:
            self.message = "Start of playlist reached."
            return self.current.song
        self.current = self.current.prev
        self.message = "Moved to previous song."
        return self.current.song

    def display_playlist(self):
            songs = []
            node = self.head
            while node is not None:
                songs.append(str(node.song))
                node = node.next
            return songs
    
    def total_duration(self):
        total = 0
        node = self.head
        while node is not None:
            total += node.song.duration
            node = node.next
        return total
    
    def reverse_playlist(self):
        node = self.head
        while node is not None:
            node.prev = node.next
            node.next = node.prev
            node.prev = node.next
            
        old_head = self.head
        self.head = self.tail
        self.tail = old_head
        self.message = "Playlist reversed successfully."

# Circular linked playlist
class CircularLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
        self.message = "Playlist is empty."

    def _node_at(self, position):
        node = self.head
        index = 0
        while index < position:
            node = node.next
            index += 1
        return node

    def _id_exists(self, song_id):
        node = self.head
        count = 0
        while count < self.size:
            if node.song.song_id == song_id:
                return True
            node = node.next
            count += 1
        return False

    def add_song(self, song):
        return self.insert_song(self.size, song)

    def insert_song(self, position, song):
        if type(position) is not int or position < 0 or position > self.size:
            self.message = "Invalid position."
            return False
        if (not isinstance(song, Song) or type(song.duration) is not int or song.duration <=0):
            self.message = "Invalid song."
            return False
        if self._id_exists(song.song_id):
            self.message = "Song ID already exists."
            return False

        new_node = CircularNode(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node
            self.current = new_node
        elif position == 0:
            new_node.next = self.head
            self.head = new_node
            self.tail.next = new_node
        elif position == self.size:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node
        else:
            prev_node = self._node_at(position - 1)
            new_node.next = prev_node.next
            prev_node.next = new_node

        self.size += 1
        self.message = "Song added successfully."
        return True

    def remove_song(self, song_id):
        if self.head is None:
            self.message = "Playlist is empty."
            return False

        prev_node = self.tail
        node = self.head
        count = 0

        while count < self.size and node.song.song_id != song_id:
            prev_node = node
            node = node.next
            count += 1

        if count == self.size:
            self.message = "Song not found."
            return False
        next_node = node.next

        if self.size == 1:
            self.head = None
            self.tail = None
            self.current = None
        else:
            prev_node.next = node.next
            if node is self.head:
                self.head = next_node
            if node is self.tail:
                self.tail = prev_node
            self.tail.next = self.head
            if node is self.current:
                self.current = node.next

        node.next = None
        self.size -= 1
        self.message = "Song removed successfully."
        return True

    def search_song(self, title):
        found = []
        node = self.head
        count = 0
        while count < self.size:
            if node.song.title.lower() == title.lower():
                found.append(node.song)
            node = node.next
            count += 1
        self.message = f"Found {len(found)} song(s) with title '{title}'."
        return found

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            self.message = "Playlist is empty."
            return None
        self.current = self.current.next
        self.message = "Moved to next song."
        return self.current.song

    def display_playlist(self):
        songs = []
        node = self.head
        count = 0
        while count < self.size:
            songs.append(str(node.song))
            node = node.next
            count += 1
        return songs

    def total_duration(self):
        total = 0
        node = self.head
        count = 0
        while count < self.size:
            total += node.song.duration
            node = node.next
            count += 1
        return total

    def reverse_playlist(self):
        if self.size <= 1:
            self.message = "Playlist reversed successfully."
            return

        prev_node = self.tail
        node = self.head
        count = 0

        while count < self.size:
            next_node = node.next
            node.next = prev_node
            prev_node = node
            node = next_node
            count += 1

        old_head = self.head
        self.head = self.tail
        self.tail = old_head
        self.tail.next = self.head
        self.message = "Playlist reversed successfully"