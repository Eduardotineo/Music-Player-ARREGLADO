import flet as ft
import flet_audio as fta

def main(page: ft.Page):

    songs = [
        {"title": "Dile al Amor", "artist": "Aventura", "album": "The Last", "src": "audio/DileAlAmor.mp3", "cover": "image/cover.png"},
        {"title": "El Malo", "artist": "Aventura", "album": "The Last", "src": "audio/ElMalo.mp3", "cover": "image/cover.png"},
        {"title": "Por Un Segundo", "artist": "Aventura", "album": "The Last", "src": "audio/PorUnSegundo.mp3", "cover": "image/cover.png"},
        {"title": "Su Veneno", "artist": "Aventura", "album": "The Last", "src": "audio/SuVeneno.mp3", "cover": "image/cover.png"},
        {"title": "Tu Jueguito", "artist": "Aventura", "album": "The Last", "src": "audio/TuJueguito.mp3", "cover": "image/cover.png"},
    ]

    i = 0
    audio = fta.Audio(src=songs[i]["src"])

    text = ft.Text()
    cover = ft.Image(src="image/cover.png", width=200, height=200)  

    def update_song():
        song = songs[i]
        audio.src = song["src"]
        text.value = f"{song['title']} - {song['artist']} - {song['album']}"
        cover.src = song["cover"]
        page.update()

    async def play(e):
        await audio.play()

    async def pause(e):
        await audio.pause()

    async def next(e):
        nonlocal i
        i = (i + 1) % len(songs)
        update_song()
        await audio.play()

    async def prev(e):
        nonlocal i
        i = (i - 1) % len(songs)
        update_song()
        await audio.play()

    page.add(
        cover,
        text,
        ft.Button("Play", on_click=play),
        ft.Button("Pause", on_click=pause),
        ft.Button("Next", on_click=next),
        ft.Button("Previous", on_click=prev),
    )

    update_song()


ft.run(main=main,assets_dir="assets")




