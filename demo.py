from song import Song
from singly_playlist import SinglyPlaylist
from doubly_playlist import doublyPlaylist
from circular_playlist import circularplaylist


def build(pl_class, name):
    print(f"\n{name} ")
    pl = pl_class()
    pl.add_song(Song(1, "Melatonin", "Tinashe", "Popstar", 180))
    pl.add_song(Song(2, "Crashout", "Tinashe", "Popstar", 240))
    pl.add_song(Song(3, "Too Easy", "Tinashe", "Popstar", 200))
    print("Playlist :")
    pl.display_playlist()
    print(f"Total duration: {pl.total_duration()}s")
    print(f"Current: {pl.current_song().title}")
    return pl



pl = build(SinglyPlaylist, "SINGLY")
pl.next_song(); pl.next_song()
print(f"After advancing to tail: {pl.current_song().title}")
print(f"Advance beyond tail returns: {pl.next_song()} (current stays {pl.current_song().title})")


pl = build(doublyPlaylist, "DOUBLY")
pl.next_song()
print(f"After next: {pl.current_song().title}")
pl.previous_song()
print(f"After previous: {pl.current_song().title}")


pl = build(circularplaylist, "CIRCULAR")
pl.next_song(); pl.next_song()
print(f"At tail: {pl.current_song().title}")
pl.next_song()
print(f"Advance from tail wraps to: {pl.current_song().title}")


print("\nSECTION 7 SCENARIO (doubly)")
pl = doublyPlaylist()
for s in [Song(1,"Leave You","FLO","TATC",180), Song(2,"Side Effects","FLO","TATC",240), Song(3,"Small Doses","FLO","TATC",200)]:
    pl.add_song(s)
pl.next_song()                      
print(f"Selected: {pl.current_song().title}")
pl.remove_song(2)
print(f"After deleting B — total: {pl.total_duration()}s, selected: {pl.current_song().title}")
pl.reverse_playlist()
print("After reverse:")
pl.display_playlist()
print(f"Still selected: {pl.current_song().title}")