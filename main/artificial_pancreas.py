
class ArtificialPancreasSystem:
    """A simplified model for data-driven glucose regulation."""

    GLUCOSE_PER_CARB = 0.5  # fixed increase per carb unit
    GLUCOSE_BURN_PER_MIN = 0.3  # fixed decrease per minute of exercise

    def __init__(self, glucose_level, insulin_sensitivity=1.0, target_glucose=100, tolerance=10):
        # TODO: initialize class attributes here
        self.glucose_level = glucose_level
        self.insulin_sensitivity = insulin_sensitivity
        self.target_glucose = target_glucose
        self.tolerance = tolerance
        self.total_insulin_delivered = 0

    def meal(self, carbs: float):
        """Simulate a meal event (input feature: carbs)."""
        # TODO: increase glucose based on carbs eaten
        self.glucose_level += carbs * self.GLUCOSE_PER_CARB

    def exercise(self, duration: float):
        """Simulate physical activity (input feature: duration)."""
        # TODO: decrease glucose based on duration of exercise
        decrease_amount = duration * self.GLUCOSE_BURN_PER_MIN

        self.glucose_level = max(0, self.glucose_level - decrease_amount)

    def predict_action(self):
        """
        Predict and apply an appropriate system action.
        Acts like a decision function in a model.
        """
        # TODO: decide what to do if glucose is too high, too low, or stable
        current_glucose = self.glucose_level
        action_name = ""
        new_glucose_level = current_glucose

        if current_glucose > self.target_glucose + self.tolerance:
            dose = current_glucose - self.target_glucose
            self.total_insulin_delivered += dose
            self.glucose_level -= dose
            action_name = "deliver_insulin"
            new_glucose_level = current_glucose - dose
            self.glucose_level = new_glucose_level

        elif current_glucose < self.target_glucose - self.tolerance:
            action_name = "warn_low_glucose"
            new_glucose_level = current_glucose

        else:
            action_name = "maintain"
            new_glucose_level = current_glucose
        return action_name, new_glucose_level



controller = ArtificialPancreasSystem(100, 1.0, 100, 10)
controller.meal(40)
controller.exercise(20)
action, level = controller.predict_action()
print(action, level)