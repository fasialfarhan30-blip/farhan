basic.showString("farhan")
music.startMelody(music.builtInMelody(Melodies.Ode), MelodyOptions.ForeverInBackground)
let player = game.createSprite(2, 4)
let mine = game.createSprite(randint(0, 4), 0)
input.onButtonPressed(Button.A, function on_button_pressed_a() {
    player.change(LedSpriteProperty.X, -1)
})
input.onButtonPressed(Button.B, function on_button_pressed_b() {
    player.change(LedSpriteProperty.X, 1)
})
basic.forever(function on_forever() {
    basic.pause(400)
    if (mine.get(LedSpriteProperty.Y) == 4) {
        game.addScore(1)
        mine.set(LedSpriteProperty.X, randint(0, 4))
        mine.set(LedSpriteProperty.Y, 0)
    } else {
        mine.change(LedSpriteProperty.Y, 1)
    }
    
    if (mine.isTouching(player)) {
        music.stopMelody(MelodyStopOptions.All)
        game.gameOver()
    }
    
})
