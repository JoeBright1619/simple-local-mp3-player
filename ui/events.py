# Check for song end
def check_music_end():
    if pygame.mixer.music.get_busy():  # Only check events when music is active
        for event in pygame.event.get():
            if event.type == pygame.USEREVENT:
                next_song()
    root.after(100, check_music_end)
