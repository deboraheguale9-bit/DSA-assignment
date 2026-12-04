from song import Song


class cnode:
    def __init__(self, song):
        self.song = song
        self.next = None


class circularplaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _find_by_id(self, song_id):
        node = self.head
        count = 0
        while count < self.size:
            if node.song.song_id == song_id:
                return node
            node = node.next
            count += 1
        return None

    def _node_before(self, target):
        if target is self.head:
            return self.tail
        node = self.head
        while node.next is not target:
            node = node.next
        return node

    def _id_exists(self, song_id):
        return self._find_by_id(song_id) is not None

    
    def add_song(self, song):
        if not isinstance(song, Song):
            return False
        if song.duration <= 0:
            return False
        if self._id_exists(song.song_id):
            return False

        node = cnode(song)

        if self.head is None:
            self.head = self.tail = self.current = node
            node.next = node          
        else:
            self.tail.next = node
            self.tail = node
            self.tail.next = self.head   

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

        node = cnode(song)

        if self.size == 0:            
            node.next = node
            self.head = self.tail = self.current = node

        elif position == 0:           
            node.next = self.head
            self.head = node
            self.tail.next = self.head   

        elif position == self.size:   
            self.tail.next = node
            self.tail = node
            self.tail.next = self.head   

        else:                         
            temp = self.head
            for _ in range(position - 1):
                temp = temp.next
            node.next = temp.next
            temp.next = node

        self.size += 1
        return True

    def remove_song(self, song_id):
        target = self._find_by_id(song_id)
        if target is None:
            return False

        if self.size == 1:           
            self.head = self.tail = self.current = None

        elif target is self.head:
            self.head = self.head.next
            self.tail.next = self.head       
            if target is self.current:
                self.current = self.head

        elif target is self.tail:
            before = self._node_before(target)
            before.next = self.head          
            self.tail = before
            if target is self.current:
                self.current = self.head     

        else:                                 
            before = self._node_before(target)
            before.next = target.next
            if target is self.current:
                self.current = target.next  

        self.size -= 1
        return True

    def search_song(self, title):
        results = []
        node = self.head
        count = 0
        while count < self.size:
            if node.song.title.lower() == title.lower():
                results.append(node.song)
            node = node.next
            count += 1
        return results

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            return None
        self.current = self.current.next    
        return self.current.song

    def display_playlist(self):
        node = self.head
        count = 0
        while count < self.size:
            print(node.song)
            node = node.next
            count += 1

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
        if self.head is None or self.size == 1:
            return

        saved_current = self.current

        prev = None
        curr = self.head
        
        for _ in range(self.size):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        self.tail = self.head
        self.head = prev
        self.tail.next = self.head     
        self.current = saved_current

