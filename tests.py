from song import Song
from singly_playlist import SinglyPlaylist
from doubly_playlist import doublyPlaylist
from circular_playlist import circularplaylist


def test_empty_playlist(cls):
    pl = cls()
    assert pl.current_song() is None
    assert pl.next_song() is None
    assert pl.total_duration() == 0
    assert pl.search_song("x") == []
    assert pl.remove_song(99) is False
    pl.display_playlist()            


def test_duplicate_id_rejected(cls):
    pl = cls()
    assert pl.add_song(Song(1,"A","a","al",100)) is True
    assert pl.add_song(Song(1,"B","b","al",200)) is False  
    assert pl.total_duration() == 100                        


def test_invalid_duration_rejected(cls):
    pl = cls()
    s = Song.__new__(Song)          
    s.song_id, s.title, s.artist, s.album, s.duration = 1,"X","x","x",-5
    assert pl.add_song(s) is False
    assert pl.total_duration() == 0


def test_out_of_range_position(cls):
    pl = cls()
    pl.add_song(Song(1,"A","a","al",100))
    assert pl.insert_song(-1, Song(2,"B","b","al",100)) is False
    assert pl.insert_song(5,  Song(2,"B","b","al",100)) is False
    assert pl.total_duration() == 100


def test_search_case_insensitive(cls):
    pl = cls()
    pl.add_song(Song(1,"Hello","a","al",100))
    assert len(pl.search_song("hello")) == 1
    assert len(pl.search_song("HELLO")) == 1


def test_head_middle_tail_insert_delete(cls):
    pl = cls()
    pl.add_song(Song(1,"A","a","al",100))
    pl.add_song(Song(2,"C","c","al",100))
    pl.insert_song(1, Song(3,"B","b","al",100))   
    pl.insert_song(0, Song(4,"Z","z","al",100))   
    pl.insert_song(pl.size, Song(5,"Y","y","al",100))  
    assert pl.total_duration() == 500
    assert pl.remove_song(4)   
    assert pl.remove_song(1)   
    assert pl.remove_song(3)   
    assert pl.total_duration() == 200


def test_current_after_delete(cls):
    pl = cls()
    for i,(n,d) in enumerate([("A",100),("B",100),("C",100)], 1):
        pl.add_song(Song(i,n,n,"al",d))
    pl.next_song()                      
    assert pl.current_song().title == "B"
    pl.remove_song(2)                    
    assert pl.current_song().title == "C"   


def run_all():
    for cls in (SinglyPlaylist, doublyPlaylist, circularplaylist):
        name = cls.__name__
        test_empty_playlist(cls)
        test_duplicate_id_rejected(cls)
        test_invalid_duration_rejected(cls)
        test_out_of_range_position(cls)
        test_search_case_insensitive(cls)
        test_head_middle_tail_insert_delete(cls)
        test_current_after_delete(cls)
        print(f"{name}: all edge-case tests passed")


if __name__ == "__main__":
    run_all()
    print("\nALL FORMAL TESTS PASSED")