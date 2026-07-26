import boto3

def get_all_resources():
    """
    Placeholder for AWS resource discovery.
    Initially, we can focus on EC2 instances to test connectivity.
    """
    # For now, explicitly set region. Should be configurable later.
    ec2 = boto3.client('ec2', region_name='us-east-1')
    response = ec2.describe_instances()
    instances = []
    for reservation in response['Reservations']:
        for instance in reservation['Instances']:
            instances.append({
                'InstanceId': instance['InstanceId'],
                'Tags': instance.get('Tags', [])
            })
    return instances
