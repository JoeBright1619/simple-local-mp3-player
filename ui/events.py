import pygame

def start_event_listener(root, app):
    def check():
        # ALWAYS check events
        for event in pygame.event.get():
            if event.type == pygame.USEREVENT:
                app.next()

        root.after(100, check)

    check()
