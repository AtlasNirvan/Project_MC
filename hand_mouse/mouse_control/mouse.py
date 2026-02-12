import pyautogui
import math

class Mouse:
    def __init__(self, smooth_factor=0.2, dead_zone=3):
        self.screen_w, self.screen_h = pyautogui.size()

        self.smooth_factor = smooth_factor
        self.dead_zone = dead_zone

        self.current_x, self.current_y = pyautogui.position()

    def move(self, x_norm, y_norm):
        target_x = int(x_norm * self.screen_w)
        target_y = int(y_norm * self.screen_h)

        dx = target_x - self.current_x
        dy = target_y - self.current_y
        distance = math.hypot(dx, dy)

        if distance < self.dead_zone:
            return

        self.current_x += dx * self.smooth_factor
        self.current_y += dy * self.smooth_factor

        pyautogui.moveTo(int(self.current_x), int(self.current_y), duration=0)

    def click(self):
        pyautogui.click()

    def down(self):
        pyautogui.mouseDown

    def up(self):
        pyautogui.mouseUp

    def scroll(self, amount):
        pyautogui.scroll(amount)
