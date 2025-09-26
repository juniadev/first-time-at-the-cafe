# The script of the game goes in this file.

# Game characters
define b = Character("Barista", color = "#723805ff")

# The game starts here.
label start:

    play music "coffee and cigarettes.mp3"

    # Show a background.
    scene bg coffee shop
    with dissolve

    "A new coffee shop has opened near your house."
    "You enter it for the first time, hoping to experiment a hot drink."

    play sound "door bell.ogg"

    # Show a character sprite and display a dialogue line.
    show barista happy
    b "Hello, welcome to our new coffee shop!"

    show barista neutral
    b "What would you like to order?"

    # Display choices
    menu:
        "Espresso":
            jump espresso
        "Cappuccino":
            jump cappuccino
        "Tea":
            jump tea

    label espresso:
        b "Classic. Strong and to the point. You seem like someone who doesn't like wasting time."
        jump final_question

    label cappuccino:
        b "Good choice! Creamy, just the right amount of sweet. Perfect for someone who enjoys comfort."
        jump final_question

    label tea:
        b "Interesting, it's not every day someone orders tea here. I bet you like peace and quiet."
        jump final_question

    label final_question:
        b "Are you going to come back tomorrow?"

    menu:
        "Definitely, yes!":
            jump return_yes
        "I'm still not sure.":
            jump return_no

    label return_yes:
        show barista happy
        b "Great! It will be a pleasure to make your drink again."
        jump ending

    label return_no:
        b "That's okay. The doors will be open whenever you want."

    label ending:
        scene black
        with fade

        centered "{color=#ffffff}Thanks for playing!{/color}"
        centered "{color=#ffffff}The End{/color}"

        # This ends the game.
        return
