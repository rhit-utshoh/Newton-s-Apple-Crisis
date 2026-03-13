import pygame
from Newton import Newton
from Spawner import AppleSpawner
from QuizManager import QuizManager
from CollisionManager import CollisionManager


class Game:
    global_high_score = 0
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.high_score= Game.global_high_score
        self.newton = Newton(screen)
        self.apple_spawner = AppleSpawner(screen)
        self.quiz_manager = QuizManager(screen, self)
        self.collision_manager = CollisionManager(self.apple_spawner)
        self.game_state = "start_screen"
        self.start_time = pygame.time.get_ticks()
        self.pause_time = 0
        self.pause_start = None
        self.game_over_reason = None

        # bgm
        self.background_music = pygame.mixer.music
        self.background_music.set_volume(0.5)

        # quiz bgm
        self.quiz_sound = pygame.mixer.Sound("../media/math_quiz.mp3")
        self.quiz_sound_channel = pygame.mixer.Channel(1)

        # sound effects
        self.apple_hit_sound = pygame.mixer.Sound("../media/apple_hit.mp3")
        self.leibniz_sound = pygame.mixer.Sound("../media/leibniz_bonus.mp3")
        self.quiz_correct_sound = pygame.mixer.Sound("../media/quiz_correct.mp3")
        self.quiz_wrong_sound = pygame.mixer.Sound("../media/quiz_wrong.mp3")
        self.game_over_sound = pygame.mixer.Sound("../media/game_over.mp3")
        self.game_over_channel = pygame.mixer.Channel(2)


    def draw_game(self):
        """ Draw all objects in the game. """
        if self.game_state == "running":
            self.apple_spawner.draw()
            self.newton.draw()
        elif self.game_state == "quiz":
            self.quiz_manager.draw()
        elif self.game_state == "game_over":
            self.show_game_over_screen()

    def run_one_cycle(self):
        """ Updates the game state and logic. """
        if self.game_state == "running":
            self.apple_spawner.spawn_apple()
            self.apple_spawner.increase_spawn_rate()
            self.apple_spawner.update()

            collision_result = self.collision_manager.check_collisions(self.newton, self.apple_spawner.apples, self.apple_spawner.leibniz_objects)

            if collision_result == "apple_hit":
                self.apple_hit_sound.play()
                self.background_music.pause()
                self.quiz_sound_channel.play(self.quiz_sound, loops=-1)
                self.newton.become_wider()
                if self.newton.height > 600:
                    self.game_state = "game_over"
                    self.game_over_reason = "size_too_large"
                else:
                    self.game_state = "quiz"
                    self.quiz_manager.start_quiz()
                    self.pause_start = pygame.time.get_ticks()
            elif collision_result == "leibniz_collected":
                self.leibniz_sound.play()
                pass

        elif self.game_state == "quiz":
            self.quiz_manager.draw()
            result = self.quiz_manager.is_feedback_done()
            if result == "correct":
                self.game_state = "running"
                self.quiz_sound_channel.stop()
                self.background_music.unpause()
            elif result == "game_over":
                self.game_state = "game_over"
                self.game_over_reason = "wrong_answer"
                self.quiz_sound_channel.stop()


    def handle_event(self, event):
        """ Handles game interactions in quiz mode. """
        if self.game_state == "quiz":
            result = self.quiz_manager.handle_input(event)
            if result == "correct":
                if self.pause_start is not None:
                    time_spent_in_quiz = pygame.time.get_ticks() - self.pause_start
                    self.pause_time += time_spent_in_quiz
                    self.pause_start = None
                self.game_state = "running"
            elif result == "game_over":
                self.game_state = "game_over"
                self.game_over_reason = "wrong_answer"

    def show_start_screen(self):
        """Display a start menu with 3 buttons: Start, Instructions, Quit."""
        waiting = True

        start_bg = pygame.image.load("../media/start_screen_bg.jpg")
        start_bg = pygame.transform.scale(start_bg, (self.screen.get_width(), self.screen.get_height()))
        self.screen.blit(start_bg, (0, 0))

        button_font = pygame.font.SysFont("Impact", 60)

        start_button_text = button_font.render("                       ", True, (0, 0, 0))
        start_button_rect = start_button_text.get_rect(center=(210, 600))

        instructions_button_text = button_font.render("                        ", True, (0, 0, 0))
        instructions_button_rect = instructions_button_text.get_rect(center=(540, 600))

        quit_button_text = button_font.render("                      ", True, (0, 0, 0))
        quit_button_rect = quit_button_text.get_rect(center=(860, 600))

        self.screen.blit(start_button_text, start_button_rect)
        self.screen.blit(instructions_button_text, instructions_button_rect)
        self.screen.blit(quit_button_text, quit_button_rect)

        pygame.display.flip()

        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mouse_pos = event.pos
                    if start_button_rect.collidepoint(mouse_pos):
                        waiting = False
                        pygame.mixer.music.stop()
                        pygame.mixer.music.load("../media/background_music.mp3")
                        pygame.mixer.music.set_volume(0.5)
                        pygame.mixer.music.play(-1)
                        self.game_state = "running"
                    elif instructions_button_rect.collidepoint(mouse_pos):
                        waiting = self.show_instructions()
                    elif quit_button_rect.collidepoint(mouse_pos):
                        pygame.quit()
                        exit()

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()


    def show_instructions(self):
        self.screen.fill((50, 50, 50))
        font = pygame.font.SysFont("Impact", 30)
        instructions_text = [
            "Use arrow keys to move Newton left/right.",
            "Dodge apples or take the quiz when you get hit.",
            "Select Quiz Answer using Arrow keys Up/Down.",
            "Collect Leibniz for a bonus shrink and score!",
            "Press any key to return to the main menu."
        ]

        y = 100
        for line in instructions_text:
            rendered = font.render(line, True, (255, 255, 255))
            rect = rendered.get_rect(center=(self.screen.get_width() // 2, y))
            self.screen.blit(rendered, rect)
            y += 60

        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    waiting = False

                elif event.type == pygame.KEYDOWN:
                    waiting = False
            pygame.time.wait(20)
    def show_game_over_screen(self):
        final_score = self.apple_spawner.score_count
        if final_score > self.high_score:
            self.high_score = final_score
            Game.global_high_score= final_score

        pygame.mixer.music.stop()

        pygame.mixer.music.load("../media/game_over.mp3")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(0)

        pygame.mixer.music.queue('../media/no_surprises.mp3')

        game_over_bg = pygame.image.load("../media/game_over.png")
        game_over_bg = pygame.transform.scale(game_over_bg, (self.screen.get_width(), self.screen.get_height()))
        self.screen.blit(game_over_bg, (0, 0))


        font = pygame.font.SysFont("impact",34)
        box_color = 'chocolate'
        comment_box_rect = pygame.Rect(100, 515, 365, 200)
        pygame.draw.rect(self.screen, box_color, comment_box_rect, border_radius=5)

        size_too_large_comments = [("Newton, you grew", "too big—game over!")]

        wrong_answer_comments = [("Wrong answer, Newton—", "calculus crushed you!")]

        if self.game_over_reason == "size_too_large":
            line1 = size_too_large_comments[0][0]
            line2 = size_too_large_comments[0][1]
        elif self.game_over_reason == "wrong_answer":
            line1 = wrong_answer_comments[0][0]
            line2 = wrong_answer_comments[0][1]

        comment1 = font.render(line1, True, (255, 255, 255))
        comment2 = font.render(line2, True, (255, 255, 255))

        comment1_rect = comment1.get_rect(center=(comment_box_rect.centerx, comment_box_rect.centery - 70))
        comment2_rect = comment2.get_rect(center=(comment_box_rect.centerx, comment_box_rect.centery-30))

        self.screen.blit(comment1, comment1_rect)
        self.screen.blit(comment2, comment2_rect)

        instruction_text = "Press R to Restart or Q to Quit"
        instruction = font.render(instruction_text, True, 'white')
        instruction_rect = instruction.get_rect(
            center=(280, 750))
        self.screen.blit(instruction, instruction_rect)

        score_text = font.render(f"Your Score: {final_score}", True, (255, 255, 255))
        score_rect = score_text.get_rect(center=(comment_box_rect.centerx, comment_box_rect.centery + 10))
        self.screen.blit(score_text, score_rect)

        high_score_text = font.render(f"High Score: {self.high_score}", True, (255, 255, 255))
        high_score_rect = high_score_text.get_rect(center=(comment_box_rect.centerx, comment_box_rect.centery + 50))
        self.screen.blit(high_score_text, high_score_rect)

        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_q):
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    waiting = False
                    self.restart_game()

    def restart_game(self):
        self.__init__(self.screen)
        pygame.mixer.music.stop()
        pygame.mixer.music.load("../media/no_surprises.mp3")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)

    def get_elapsed_time(self):
        now = pygame.time.get_ticks()
        total_ms = now - self.start_time - self.pause_time
        if self.game_state == "quiz" and self.pause_start is not None:
            total_ms -= (now - self.pause_start)
        return total_ms // 1000
