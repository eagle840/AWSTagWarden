import yaml
from pathlib import Path

def load_policy(file_path: str = "policy.yaml"):
    """Loads the policy YAML file."""
    path = Path(file_path)
    if not path.exists():
        return None
    with open(path, "r") as f:
        return yaml.safe_load(f)

def evaluate_compliance(resource_tags, policy):
    """
    Evaluates a resource against a policy.
    Returns a dict with 'compliant' (bool) and 'missing_tags' (list).
    """
    required_tags = policy.get('required_tags', [])
    existing_tags = {tag['Key']: tag['Value'] for tag in resource_tags}
    
    missing_tags = [tag for tag in required_tags if tag not in existing_tags]
    
    return {
        'compliant': len(missing_tags) == 0,
        'missing_tags': missing_tags
    }
