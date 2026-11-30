import json

def evaluate_luminance(theme):
    """Evaluates the average luminance of a theme."""
    return sum(theme['colors'].values()) / len(theme['colors'])

def evaluate_glare(theme):
    """Evaluates the glare by comparing the brightest and dimmest colors."""
    return max(theme['colors'].values()) / min(theme['colors'].values())

def evaluate_contrast(theme):
    """Evaluates the contrast by comparing the brightest and dimmest colors."""
    return max(theme['colors'].values()) / min(theme['colors'].values()) if min(theme['colors'].values()) != 0 else float('inf')

def demo() -> dict:
    """Runs the evaluation functions on sample data."""
    day_theme = {'colors': {'red': 255, 'green': 255, 'blue': 255}}
    night_theme = {'colors': {'red': 50, 'green': 50, 'blue': 50}}
    return {
        'day_luminance': evaluate_luminance(day_theme),
        'night_luminance': evaluate_luminance(night_theme),
        'day_glare': evaluate_glare(day_theme),
        'night_glare': evaluate_glare(night_theme),
        'day_contrast': evaluate_contrast(day_theme),
        'night_contrast': evaluate_contrast(night_theme)
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
