led.enable(True)

def on_forever():
    led.toggle(1, 0)
    basic.pause(500)
    led.toggle(1, 0)
    basic.pause(500)
    led.toggle(3, 4)
    basic.pause(500)
    led.toggle(3, 4)
    basic.pause(500)
basic.forever(on_forever)
