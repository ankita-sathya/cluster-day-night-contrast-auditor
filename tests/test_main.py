from src.main import evaluate_luminance, evaluate_glare, evaluate_contrast, demo

def test_evaluate_luminance():
    day_theme = {'colors': {'red': 255, 'green': 255, 'blue': 255}}
    night_theme = {'colors': {'red': 50, 'green': 50, 'blue': 50}}
    assert evaluate_luminance(day_theme) == 255.0
    assert evaluate_luminance(night_theme) == 50.0

def test_evaluate_glare():
    day_theme = {'colors': {'red': 255, 'green': 255, 'blue': 255}}
    night_theme = {'colors': {'red': 50, 'green': 50, 'blue': 50}}
    assert evaluate_glare(day_theme) == 1.0
    assert evaluate_glare(night_theme) == 1.0

def test_evaluate_contrast():
    day_theme = {'colors': {'red': 255, 'green': 255, 'blue': 255}}
    night_theme = {'colors': {'red': 50, 'green': 50, 'blue': 50}}
    assert evaluate_contrast(day_theme) == 1.0
    assert evaluate_contrast(night_theme) == 1.0

def test_demo():
    result = demo()
    assert result['day_contrast'] == 1.0
    assert result['day_glare'] == 1.0
    assert result['day_luminance'] == 255.0
    assert result['night_contrast'] == 1.0
    assert result['night_glare'] == 1.0
    assert result['night_luminance'] == 50.0
