class mus:
    def __init__(self, box_name):
        self.box_name = box_name
        self.songs = []
box=mus("my box")
box.songs.append("song1")
box.songs.append("song2")
box.songs.append("song3")
box.songs.remove("song2")
for s in box.songs:
    print(s)
