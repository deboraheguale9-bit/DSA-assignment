from song import Song


class dNode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None


class doublyPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0


    def _find_by_id(self, song_id):
        temp = self.head
        while temp is not None:
            if temp.song.song_id == song_id:
                return temp
            temp = temp.next
        return None

    def _node_before(self, target):
        temp = self.head
        while temp is not None:
            if temp.next is target:
                return temp
            temp = temp.next
        return None

    def _id_exists(self, song_id):
        return self._find_by_id(song_id) is not None

   
    def add_song(self, song):
        if not isinstance(song, Song):
            return False
        if song.duration <= 0:
            return False
        if self._id_exists(song.song_id):
            return False

        node = dNode(song)

        if self.head is None:
            self.head = self.tail = self.current = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

        self.size += 1
        return True

    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            return False
        if not isinstance(song, Song):
            return False
        if song.duration <= 0:
            return False
        if self._id_exists(song.song_id):
            return False

        node = dNode(song)

        
        if position == 0:
            node.next = self.head
            if self.head is not None:
                self.head.prev = node
            self.head = node
            if self.size == 0:
                self.tail = node
                self.current = node

        
        elif position == self.size:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

        
        else:
            temp = self.head
            for _ in range(position - 1):
                temp = temp.next
            node.next = temp.next
            node.prev = temp
            temp.next.prev = node
            temp.next = node

        self.size += 1
        if self.size == 1:
            self.current = node
        return True

    def remove_song(self, song_id):
        target = self._find_by_id(song_id)
        if target is None:
            return False

        before = self._node_before(target)

        
        if target is self.head:
            self.head = self.head.next
            if self.head is not None:
                self.head.prev = None
            else:
                self.tail = None
                self.current = None

       
        elif target is self.tail:
            before.next = None
            self.tail = before

        else:
            before.next = target.next
            target.next.prev = before

        
        if target is self.current:
            if target.next is not None:
                self.current = target.next
            elif before is not None:
                self.current = before
            else:
                self.current = None

        self.size -= 1
        return True

    def search_song(self, title):
        results = []
        temp = self.head
        while temp is not None:
            if temp.song.title.lower() == title.lower():
                results.append(temp.song)
            temp = temp.next
        return results

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None or self.current is self.tail:
            return None
        self.current = self.current.next
        return self.current.song

    def previous_song(self):
        if self.current is None or self.current is self.head:
            return None
        self.current = self.current.prev
        return self.current.song

    def display_playlist(self):
        temp = self.head
        while temp is not None:
            print(temp.song)
            temp = temp.next

    def total_duration(self):
        total = 0
        temp = self.head
        while temp is not None:
            total += temp.song.duration
            temp = temp.next
        return total

    def reverse_playlist(self):
        if self.head is None:
            return

        saved_current = self.current

        prev = None
        curr = self.head
        while curr is not None:
            nxt = curr.next
            curr.next = curr.prev
            curr.prev = nxt
            prev = curr
            curr = nxt

        self.tail = self.head
        self.head = prev
        self.current = saved_current

