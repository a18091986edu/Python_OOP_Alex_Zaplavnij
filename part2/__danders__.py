class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return self.name == other.name and self.age == other.age


p1 = Person("test", 10)
p2 = Person("test", 10)
p3 = Person("test2", 10)
print(p1 == p2)
print(p1 == p3)

class Playlist:
    def __init__(self, title, songs):
        self.title = title
        self.songs = songs

    def __len__(self):
        return len(self.songs)
    
    class Grades:
    def __init__(self):
        self._grades = {"math": 5, "history": 4}

    def __getitem__(self, subject):
        return self._grades[subject]


############################################################################################################
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __lt__(self, other):
        if not isinstance(other, Item):
            return NotImplemented
        return self.price < other.price

    def __repr__(self):
        return f"Item({self.name!r}, {self.price!r})"
