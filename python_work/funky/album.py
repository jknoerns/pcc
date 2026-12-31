def make_album(artist_name,album_title,num_songs=None):
    """Returns a dictionary defining an album"""
    album = {'artist_name': artist_name, 'album_title': album_title}
    if num_songs:
        album['num_songs'] = num_songs
    return album


a_album = make_album('Local H','Pack up the cats')
print(a_album)

b_album = make_album('Moth','I see sound')
print(b_album)

c_album = make_album('Queens of the Stoneage','Songs for the deaf')
print(c_album)

d_album = make_album('Livin Color','Vivid',11)
print(d_album)

e_album = make_album('U2','Actung Baby',15)
print(e_album)