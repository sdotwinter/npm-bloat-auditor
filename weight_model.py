WEIGHT_HINTS = {
    'react': 45,
    'next': 80,
    'webpack': 70,
    'vite': 35,
    'moment': 55,
    'lodash': 40,
    'typescript': 50,
    'rxjs': 48,
}

def estimate_weight(pkg_name: str):
    return WEIGHT_HINTS.get(pkg_name.lower(), 20)

def impact_score(weight: int, is_dev: bool):
    factor = 0.7 if is_dev else 1.0
    return round(weight * factor, 2)
