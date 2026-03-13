import pygame
import random


class QuizManager:
    def __init__(self, screen, game):
        self.screen = screen
        self.game = game

        self.title_font = pygame.font.SysFont("timesnewroman", 48)
        self.font = pygame.font.SysFont("timesnewroman", 36)

        self.easy_questions = [
            ("What is the derivative of x^2?", ["x", "2x", "x^2", "2"], 1),
            ("What is the derivative of a constant (e.g., 5)?", ["5", "1", "0", "-5"], 2),
            ("What is the derivative of x?", ["1", "x", "0", "2x"], 0),
        ]
        self.medium_questions = [
            ("What is the derivative of sin(x)?", ["tan(x)", "-sin(x)", "cos(x)", "x"], 2),
            ("What is the derivative of cos(x)?", ["sin(x)", "-sin(x)", "-cos(x)", "x"], 1),
            ("What is the derivative of e^x?", ["e^(x-1)", "x^e", "e^x", "1/e^x"], 2),
            ("What is the integral of 2x?", ["x^2 + C", "2x^2 + C", "x + C", "2x + C"], 0),
        ]
        self.hard_questions = [
            ("What is the derivative of ln(|x|)?", ["x", "-1/x", "1/x", "1/x^2"], 2),
            ("What is the second derivative of x^3?", ["6x", "3x^2", "9x", "0"], 0),
            ("Evaluate ∫(3x^2 + 2x) dx?", ["x^3 + 2x + C", "x^3 + x^2 + C", "3x^3 + x^2 + C", "x^3 + x + C"], 1),
            ("What is the derivative of tan(x)?", ["sin(x)", "cos(x)", "sec^2(x)", "cot(x)"], 2),
            ("Find the integral of 1/(x^2 + 1)?", ["arctan(x) + C", "ln(x^2 + 1) + C", "1/x + C", "x/(x^2 + 1) + C"], 0),
        ]

        self.current_question = None
        self.answer_choices = []
        self.correct_answer_index = None
        self.selected_index = 0
        self.active = False
        self.showing_feedback = False
        self.feedback_start_time = 0
        self.feedback_duration = 2000
        self.feedback_result = None
        self.quiz_count = 0

    def start_quiz(self):
        self.quiz_count += 1

        if self.quiz_count <= 2:
            difficulty = self.easy_questions
        elif 3 <= self.quiz_count <= 4:
            difficulty = self.medium_questions
        else:
            difficulty = self.hard_questions

        self.current_question, self.answer_choices, self.correct_answer_index = random.choice(difficulty)
        self.selected_index = 0
        self.active = True
        self.showing_feedback = False

    def draw(self):
        #
        overlay = pygame.Surface((self.screen.get_width(), self.screen.get_height()), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        self.screen.blit(overlay, (0, 0))

        if self.showing_feedback:
            feedback_text = "Correct!" if self.feedback_result == "correct" else "Wrong!"
            feedback_color = (0, 255, 0) if self.feedback_result == "correct" else (255, 0, 0)
            feedback = self.font.render(feedback_text, True, feedback_color)
            feedback_rect = feedback.get_rect(center=(self.screen.get_width() // 2, 350))
            self.screen.blit(feedback, feedback_rect)
        else:
            title = self.title_font.render("Quiz Time!", True, (255, 255, 0))
            title_rect = title.get_rect(center=(self.screen.get_width() // 2, 50))
            self.screen.blit(title, title_rect)

            question = self.font.render(self.current_question, True, (255, 255, 255))
            question_rect = question.get_rect(center=(self.screen.get_width() // 2, 150))
            self.screen.blit(question, question_rect)

            for i, answer in enumerate(self.answer_choices):
                color = (255, 255, 0) if i == self.selected_index else (255, 255, 255)
                answer_text = self.font.render(f"{i + 1}. {answer}", True, color)
                y_pos = 250 + i * 50
                answer_rect = answer_text.get_rect(center=(self.screen.get_width() // 2, y_pos))
                self.screen.blit(answer_text, answer_rect)

            instructions = self.font.render("Use up/down to select, Enter to confirm", True, (255, 255, 255))
            instructions_rect = instructions.get_rect(center=(self.screen.get_width() // 2, 600))
            self.screen.blit(instructions, instructions_rect)

    def handle_input(self, event):
        if not self.showing_feedback and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                self.selected_index = (self.selected_index + 1) % len(self.answer_choices)
            elif event.key == pygame.K_UP:
                self.selected_index = (self.selected_index - 1) % len(self.answer_choices)
            elif event.key == pygame.K_RETURN:

                self.game.quiz_sound_channel.stop()
                if self.selected_index == self.correct_answer_index:
                    self.feedback_result = "correct"
                    self.game.quiz_correct_sound.play()
                else:
                    self.feedback_result = "game_over"
                    self.game.quiz_wrong_sound.play()
                self.showing_feedback = True
                self.feedback_start_time = pygame.time.get_ticks()

    def is_feedback_done(self):
        if self.showing_feedback and (pygame.time.get_ticks() - self.feedback_start_time > self.feedback_duration):
            self.showing_feedback = False
            self.active = False
            return self.feedback_result
        return None

    def reset_quiz_count(self):
        self.quiz_count = 0