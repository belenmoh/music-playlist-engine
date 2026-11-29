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