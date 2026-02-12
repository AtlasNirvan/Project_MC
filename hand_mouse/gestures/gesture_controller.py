from utils.math_utils import distance

class GestureController:
    def is_click(self, index_tip, thumb_tip):
        return distance(index_tip, thumb_tip) < 30