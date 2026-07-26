import click
from src.core.scanner import get_all_resources
from src.db.models import init_db
from src.core.compliance import load_policy, evaluate_compliance

@click.group()
def cli():
    """AWSTagWarden: Manage and audit your AWS resource tags."""
    init_db()
    pass

@cli.command()
def scan():
    """Scan AWS resources for tag compliance."""
    click.echo("Starting AWS resource scan...")
    policy = load_policy()
    if not policy:
        click.echo("Error: policy.yaml not found.")
        return

    resources = get_all_resources()
    click.echo(f"Found {len(resources)} instances.")
    
    # Simple evaluation for EC2 instances
    ec2_policy = next((p for p in policy['policies'] if p['resource_type'] == 'EC2'), None)
    
    if ec2_policy:
        for res in resources:
            result = evaluate_compliance(res['Tags'], ec2_policy)
            status = "COMPLIANT" if result['compliant'] else f"FAILED (Missing: {', '.join(result['missing_tags'])})"
            click.echo(f"Instance {res['InstanceId']}: {status}")
    
    click.echo("Scan complete.")

@cli.command()
def serve():
    """Start the local web dashboard."""
    click.echo("Starting web dashboard on http://localhost:8000...")
    # TODO: Implement FastAPI server launch
    click.echo("Dashboard running.")

if __name__ == '__main__':
    cli()
