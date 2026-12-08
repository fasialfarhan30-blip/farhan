basic.show_string("farhan")
music.start_melody(music.built_in_melody(Melodies.ODE), MelodyOptions.FOREVER_IN_BACKGROUND)

player = game.create_sprite(2, 4)
mine = game.create_sprite(randint(0, 4), 0)

def on_button_pressed_a():
    player.change(LedSpriteProperty.X, -1)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    player.change(LedSpriteProperty.X, 1)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_forever():
    basic.pause(400)
    if mine.get(LedSpriteProperty.Y) == 4:
        game.add_score(1)
        mine.set(LedSpriteProperty.X, randint(0, 4))
        mine.set(LedSpriteProperty.Y, 0)
    else:
        mine.change(LedSpriteProperty.Y, 1)
    if mine.is_touching(player):
        music.stop_melody(MelodyStopOptions.ALL)
        game.game_over()
basic.forever(on_forever)

