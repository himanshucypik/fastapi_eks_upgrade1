from fastapi import APIRouter
<<<<<<< HEAD
from app.service.eks_upgrade import upgrade_cluster_sequential, upgrade_nodegroup_latest

router = APIRouter()

@router.post("/upgrade-cluster/")
def upgrade_cluster(cluster_name: str):
    return upgrade_cluster_sequential(cluster_name)

@router.post("/upgrade-nodegroup/")
def upgrade_nodegroup(cluster_name: str, nodegroup_name: str):
    return upgrade_nodegroup_latest(cluster_name, nodegroup_name)
=======
from app.service.eks_upgrade import (
    upgrade_cluster_version,
    upgrade_nodegroup_version,
    upgrade_addon
)

router = APIRouter()

@router.post("/upgrade/cluster/{cluster_name}")
def upgrade_cluster(cluster_name: str, version: str = ""):
    return upgrade_cluster_version(cluster_name, version)

@router.post("/upgrade/nodegroup/{cluster_name}/{nodegroup_name}")
def upgrade_nodegroup(cluster_name: str, nodegroup_name: str):
    return upgrade_nodegroup_version(cluster_name, nodegroup_name)

@router.post("/upgrade/addon/{cluster_name}/{addon_name}")
def upgrade_eks_addon(cluster_name: str, addon_name: str):
    return upgrade_addon(cluster_name, addon_name)
>>>>>>> 2477a39 ( eks upgrade)
