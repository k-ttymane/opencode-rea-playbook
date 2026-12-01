"""Synthetic source-debugging fixture; intentional defect in limit handling."""
def effective_limit(config, default=20):
    return config.get('limit') or default
