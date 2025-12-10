import pprint
import os
import json
from botocore.exceptions import ClientError
import boto3

ec2 = boto3.client('ec2', 'us-east-1')

# Default parameters
default_vpcid="vpc-0e405d36ed05ad612"
default_subnetid="subnet-0ba00b1f35cb22c27"
default_instance_type="t2.micro"
default_imagesid="ami-052064a798f08f0d3"


def user_inputs():
    keypair_name = str(input("Enter Key Pair Name: "))
    security_group_name = str(input("Enter Security Group Name: "))
    # subnet_id = str(input(f"Enter Subnet ID (default: {default_subnetid}): ") or default_subnetid)
    vpcid = str(input(f"Enter VPC ID (default: {default_vpcid}): ") or default_vpcid)
    instance_type = str(input(f"Enter Instance Type (default: {default_instance_type}): ") or default_instance_type)
    imagesid = str(input(f"Enter AMI ID (default: {default_imagesid}): ") or default_imagesid)
    return keypair_name, security_group_name, vpcid, instance_type, imagesid

def create_key_pair(keypair_name):
    try:
        key_pair = ec2.create_key_pair(KeyName=keypair_name, KeyType='rsa', KeyFormat='pem',
                                    TagSpecifications=[
                                        {
                                            'ResourceType': 'key-pair',
                                            'Tags': [
                                                {
                                                    'Key': 'Name',
                                                    'Value': keypair_name
                                                },
                                            ]
                                        },
                                    ])
        
        with open(f"{keypair_name}.pem", "w") as file:
            file.write(key_pair['KeyMaterial'])
            os.chmod(f"{keypair_name}.pem", 0o400)
            print(f"Key Pair {keypair_name} created and saved to {keypair_name}.pem")
            print("Key Pair fingerprint:", key_pair['KeyFingerprint'])
            print("Key Pair id:", key_pair['KeyPairId'])
            # pprint.pprint("Keypair details:",key_pair, indent=4)
            # print(json.dumps(key_pair, indent=4))
            return key_pair

    except ClientError as e:
        if e.response['Error']['Code'] == 'InvalidKeyPair.Duplicate':
            print(f"Key Pair '{keypair_name}' already exists. Skipping creation.")
            return keypair_name
        else:
            print(f"An unexpected error occurred while creating key pair: {e}")
            raise


def create_security_group(security_group_name, vpcid):
    security_group_id = None
    try:
        security_group = ec2.create_security_group(GroupName=security_group_name,
                                            Description='Security group for EC2 instances',
                                            VpcId=vpcid,
                                            TagSpecifications=[
                                                {
                                                    'ResourceType': 'security-group',
                                                    'Tags': [
                                                        {
                                                            'Key': 'Name',
                                                            'Value': security_group_name
                                                        },
                                                    ]
                                                },
                                            ])
        # print(f"Security Group :", security_group)
        security_group_id = security_group['GroupId']
        print("Security Group ID:", security_group_id)
        print("Security Group arn:", security_group['SecurityGroupArn'])
        # pprint.pprint("Security Group details:",security_group, indent=4)
        # print(json.dumps(security_group, indent=4))
        try:
            ingress1 = ec2.authorize_security_group_ingress( GroupId=security_group_id,
                IpPermissions=[
                    {'IpProtocol': 'tcp',
                    'FromPort': 22,
                    'ToPort': 22,
                    'IpRanges': [{'CidrIp': '0.0.0.0/0'}]
                }]
            )

            print(f"Ingress rule for SSH added to security group '{ingress1['SecurityGroupRules'][0]['SecurityGroupRuleId']}':")
        except ClientError as e:
            if e.response['Error']['Code'] == 'InvalidPermission.Duplicate':
                print("SSH ingress rule already exists.")
            else:
                print(f"An error occurred while adding ingress rule: {e}")

    except ClientError as e:
        if e.response['Error']['Code'] == 'InvalidGroup.Duplicate':
            print(f"Security Group '{security_group_name}' already exists. Skipping creation.")
        else:
            print(f"An unexpected error occurred while creating security group: {e}")
            raise
    return security_group_id


def create_ec2_instance(imagesid, instance_type, keypair_name, security_group_id):
    try:
        ec2_instance = ec2.run_instances(
            ImageId=imagesid,
            InstanceType=instance_type,
            KeyName=keypair_name,
            MaxCount=1,
            MinCount=1,
            SecurityGroupIds=[
                security_group_id,
            ],
            TagSpecifications=[
                {
                    'ResourceType': 'instance',
                    'Tags': [
                        {
                            'Key': 'Name',
                            'Value': keypair_name
                        },
                    ]
                }
            ]
        )

        instance_id = ec2_instance['Instances'][0]['InstanceId']
        print(f"Waiting for EC2 instance {instance_id} to be in 'running' state...")
        

        ec2_waiter = ec2.get_waiter('instance_running')
        ec2_waiter.wait(InstanceIds=[instance_id])
        
        response = ec2.describe_instances(InstanceIds=[instance_id])
        ec2_instance_details = response['Reservations'][0]['Instances'][0]

        print("EC2 Instance Created %s" % ec2_instance_details['InstanceId'])
        print("EC2 Instance State %s" % ec2_instance_details['State']['Name'])
        print("EC2 Instance Private IP %s" % ec2_instance_details['PrivateIpAddress'])
        print("EC2 Instance Public IP %s" % ec2_instance_details['PublicIpAddress'])
        return ec2_instance_details

    except ClientError as e:
        print(f"An error occurred while creating EC2 instance: {e}")
        raise

if __name__ == "__main__":
    keypair_name, security_group_name, vpcid, instance_type, imagesid = user_inputs()
    create_key_pair(keypair_name)
    create_security_group(security_group_name, vpcid)
    create_ec2_instance(imagesid, instance_type, keypair_name, security_group_name)
