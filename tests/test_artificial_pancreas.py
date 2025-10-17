import pytest
import main.artificial_pancreas as artificial_pancreas

def setup_system():
    return artificial_pancreas.ArtificialPancreasSystem(100, 1.0, 100, 10)


def test_glucose_increases_after_meal():
    #TODO
    system = setup_system()
    system.meal(carbs=50)
    assert system.glucose_level == 125

def test_glucose_never_below_min():
    # TODO
    system = artificial_pancreas.ArtificialPancreasSystem(glucose_level=10)
    system.exercise(duration=100)
    assert system.glucose_level >= 0

def test_glucose_decreases_after_excercise():
    # TODO
    system = setup_system()
    system.exercise(duration=20)
    assert system.glucose_level == 94

def test_too_high_glucose():
    system = artificial_pancreas.ArtificialPancreasSystem(glucose_level=150)
    action, level = system.predict_action()
    assert action == "deliver_insulin"

def test_too_low_glucose():
    system = artificial_pancreas.ArtificialPancreasSystem(glucose_level=70)
    action, level = system.predict_action()
    assert action == "warn_low_glucose"

def test_glucose_within_target_range():
    system = artificial_pancreas.ArtificialPancreasSystem(glucose_level=105)
    action, level = system.predict_action()
    assert action == "maintain"


def test_total_insulin_tracking():
    system = artificial_pancreas.ArtificialPancreasSystem(glucose_level=130)
    system.predict_action()
    assert system.total_insulin_delivered == 30

def test_multiple_sequential_events():
    system = setup_system()
    system.meal(carbs=100)
    system.predict_action()
    system.exercise(duration=50)
    system.predict_action()
    assert system.glucose_level == 85

