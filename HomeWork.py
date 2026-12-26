import pygame
pygame.init()

#Screen
screen = pygame.display.set_mode((800, 550))
pygame.display.set_caption("Match the fighter to Their Weapon!")

font = pygame.font.SysFont(None, 30)
title_font = pygame.font.SysFont(None, 40)

#Characters and weapons
characters = ["Ninja", "Archer", "Wizard"]
weapons = ["Bow", "Wand", "Sword"]

#Correct answers
answers = {
    "Ninja": "Sword",
    "Archer": "Bow",
    "Wizard": "Wand"
}

#Pos
character_positions = [180, 320, 230]
weapon_positions = [180, 320, 230]

selected = None
lines = []
message = "Choose a character!"

running = True

while running:

    screen.fill("white")

    #Title
    title = title_font.render(
        "MATCH THE FIGHTER TO THEIR WEAPON!", True, "blue")
    screen.blit(title, (100, 50))

    #Headings
    screen.blit(font.render("CHARACTERS", True, "black"), (100, 110))
    screen.blit(font.render("WEAPONS", True, "black"), (600, 110))

    # Draw characters
    for i in range(3):
        pygame.draw.circle(screen, "blue",
                           (120, character_positions[i]), 15, 3)

        screen.blit(font.render(characters[i], True, "black"),
                    (160, character_positions[i] - 15))

    #Draw weapons
    for i in range(3):
        pygame.draw.circle(screen, "blue",
                           (680, weapon_positions[i]), 15, 3)

        screen.blit(font.render(weapons[i], True, "black"),
                    (570, weapon_positions[i] - 15))

    #Draw connecting lines
    for line in lines:
        pygame.draw.line(screen, line[2], line[0], line[1], 4)

    #Message
    screen.blit(font.render(message, True, "black"), (300, 460))

    #Restart button
    pygame.draw.rect(screen, "blue", (330, 490, 140, 40))
    screen.blit(font.render("RESTART", True, "white"), (345, 500))

    pygame.display.update()

    #Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:

            x, y = event.pos

            #Restart
            if 330 <= x <= 470 and 490 <= y <= 530:
                selected = None
                lines = []
                message = "Choose a character!"

            #Select character
            elif abs(x - 120) < 20:
                for i in range(3):
                    if abs(y - character_positions[i]) < 20:
                        selected = characters[i]
                        message = "Selected " + selected

            #sSelect weapon
            elif abs(x - 680) < 20 and selected != None:
                for i in range(3):
                    if abs(y - weapon_positions[i]) < 20:

                        weapon = weapons[i]

                        start = (120, character_positions[
                            characters.index(selected)])

                        end = (680, weapon_positions[i])

                        colour = "green" if answers[selected] == weapon else "red"

                        message = "CORRECT!" if colour == "green" else "INCORRECT!"

                        lines.append((start, end, colour))
                        selected = None

pygame.quit()
