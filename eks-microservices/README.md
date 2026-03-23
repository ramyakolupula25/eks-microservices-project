# EKS Microservices Project
## End-to-End CI/CD with GitHub Actions + AWS EKS + Helm + Terraform

---

## Project Structure

```
eks-microservices/
├── app/
│   ├── service-a/          # Flask Frontend Service (port 5000)
│   │   ├── app.py
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   └── service-b/          # Flask Backend API Service (port 5001)
│       ├── app.py
│       ├── Dockerfile
│       └── requirements.txt
├── .github/
│   └── workflows/
│       └── ci-cd.yml       # GitHub Actions pipeline
├── terraform/
│   ├── main.tf             # EKS + VPC + ECR provisioning
│   └── variables.tf
├── helm/
│   ├── Chart.yaml
│   ├── values.yaml
│   └── templates/
│       ├── deployment.yaml
│       └── service-hpa.yaml
└── README.md
```

---

## Prerequisites

- AWS account with IAM user (Access Key + Secret Key)
- Terraform >= 1.5.0 installed
- kubectl installed
- Helm >= 3.14 installed
- Docker installed
- GitHub account

---

## Step 1: Provision Infrastructure with Terraform

```bash
cd terraform/

# Initialize Terraform
terraform init

# Preview what will be created
terraform plan

# Create EKS cluster, VPC, ECR repos (takes ~15 mins)
terraform apply -auto-approve
```

**Resources created:**
- VPC with public + private subnets
- EKS cluster (2x t3.medium nodes)
- ECR repositories: service-a, service-b

---

## Step 2: Configure GitHub Secrets

Go to your GitHub repo → **Settings → Secrets and variables → Actions**

Add these secrets:

| Secret Name         | Value                          |
|---------------------|--------------------------------|
| `AWS_ACCESS_KEY_ID` | Your IAM user access key       |
| `AWS_SECRET_ACCESS_KEY` | Your IAM user secret key   |
| `AWS_ACCOUNT_ID`    | Your 12-digit AWS account ID   |

---

## Step 3: Push Code & Trigger Pipeline

```bash
git init
git remote add origin https://github.com/YOUR_USERNAME/eks-microservices.git
git add .
git commit -m "Initial commit - EKS microservices project"
git push origin main
```

The GitHub Actions pipeline will automatically:
1. Build Docker images for service-a and service-b
2. Push images to AWS ECR with the commit SHA as tag
3. Deploy to EKS using Helm with HPA enabled

---

## Step 4: Monitor Deployment

```bash
# Connect to EKS cluster
aws eks update-kubeconfig --region ap-south-1 --name eks-microservices-cluster

# Check pods
kubectl get pods -n microservices

# Check services
kubectl get svc -n microservices

# Check HPA (auto-scaling)
kubectl get hpa -n microservices

# Check logs
kubectl logs -l app=service-a -n microservices
```

---

## CI/CD Pipeline Flow

```
Developer pushes to main
        │
        ▼
GitHub Actions triggered
        │
        ├─► Build Docker image (service-a)
        ├─► Build Docker image (service-b)
        ├─► Push both images to AWS ECR
        │
        ▼
Deploy Job (only on main branch)
        │
        ├─► aws eks update-kubeconfig
        ├─► helm upgrade --install service-a
        ├─► helm upgrade --install service-b
        └─► kubectl verify deployment
```

---

## Resume Bullet Points (copy-paste ready)

- Provisioned AWS EKS cluster with VPC, subnets, and IAM roles using Terraform IaC
- Containerized 2 Python Flask microservices with Docker and pushed to AWS ECR
- Implemented GitHub Actions CI/CD pipeline to automate build, push, and EKS deployment
- Deployed microservices to EKS using Helm charts with liveness/readiness probes
- Configured Horizontal Pod Autoscaler (HPA) to scale pods based on CPU utilization

---

## Cleanup (avoid AWS charges)

```bash
# Remove Helm releases
helm uninstall service-a -n microservices
helm uninstall service-b -n microservices

# Destroy Terraform infra
cd terraform/
terraform destroy -auto-approve
```
