class Musician:
    def __init__(self, name):
        self.name = name
    def test1(self):
        print("test1")
    def tett2(self):
        print("test2")
class MusicianPlus(Musician):
    def __init__(self, name):
        Musician.__init__(self, name)
        print("Musician Plus")
        def test3(self):
            print("test3")
musician = Musician("Buse")
musicianPlus = MusicianPlus("Buse Ulukaya")
print(musician.name)
print(musicianPlus.name)
