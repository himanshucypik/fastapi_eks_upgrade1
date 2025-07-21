import boto3
<<<<<<< HEAD
import time

client = boto3.client("eks", region_name="us-east-2")

# Cluster versions to upgrade sequentially
VERSIONS = [    "1.29","1.30", "1.31", "1.33"]

def upgrade_cluster_sequential(cluster_name: str):
    upgrades = []
    current = client.describe_cluster(name=cluster_name)['cluster']['version']
    print("Current:", current)

    for v in VERSIONS:
        if float(v) > float(current):
            client.update_cluster_version(name=cluster_name, version=v)
            upgrades.append(f"Upgraded to {v}")
            print(f"Waiting for version {v} to become active...")
            wait_for_cluster(cluster_name)
            current = v

    return {"status": "done", "upgrade_path": upgrades}


def wait_for_cluster(cluster_name: str):
    while True:
        response = client.describe_cluster(name=cluster_name)
        status = response['cluster']['status']
        if status == 'ACTIVE':
            break
        time.sleep(10)

def upgrade_nodegroup_latest(cluster_name: str, nodegroup_name: str):
    latest_version = "1.33"  # You can fetch from API or make it dynamic if needed
    client.update_nodegroup_version(
        clusterName=cluster_name,
        nodegroupName=nodegroup_name,
        version=latest_version
    )
    return {"status": "nodegroup upgrade triggered", "version": latest_version}
=======
from app.config import AWS_REGION

def get_eks_client():
    return boto3.client("eks", region_name=AWS_REGION)

def upgrade_cluster_version(cluster_name: str, version: str = ""):
    client = get_eks_client()
    return client.update_cluster_version(
        name=cluster_name,
        version=version
    )

def upgrade_nodegroup_version(cluster_name: str, nodegroup_name: str):
    client = get_eks_client()
    return client.update_nodegroup_version(
        clusterName=cluster_name,
        nodegroupName=nodegroup_name
    )

def upgrade_addon(cluster_name: str, addon_name: str):
    client = get_eks_client()
    return client.update_addon(
        clusterName=cluster_name,
        addonName=addon_name,
        resolveConflicts='OVERWRITE'
    )
>>>>>>> 2477a39 ( eks upgrade)
