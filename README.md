# Music Playlist Engine

## About the project

This is a Python project for my Data Structures and Algorithms course. It shows three ways to store a music playlist using linked lists:

1. Singly linked list
2. Doubly linked list
3. Circular singly linked list

The program does not play music. It only stores song information and moves a `current` reference from one song to another.

## Files

- `music_playlist.py` - Song class, node classes and the three playlist classes.
- `demo.py` - A short example using songs A, B and C.
- `test_music_playlist.py` - Tests for the main operations and edge cases.
- `report.docx` - Project report with diagrams and time complexity.

## How to run

You need Python 3. Open this folder in VS Code or a terminal.

Run the example:

```bash
python demo.py
```

Run the tests:

```bash
python test.py
```

There are no extra packages to install.

## Basic idea

Each song is stored inside a node. The node links connect the songs. Every playlist keeps track of its `head`, `tail`, `current` song and `size`.

- In a singly linked list, each node points to the next node.
- In a doubly linked list, each node points to the next and previous nodes.
- In a circular singly linked list, the last node points back to the first node.

The search and display methods return Python lists because they are results, not the playlist itself. The playlist is still built and changed using linked nodes.
