variable "aws_region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "ap-south-1"  # Mumbai - closest to Hyderabad
}

variable "cluster_name" {
  description = "EKS cluster name"
  type        = string
  default     = "eks-microservices-cluster"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}
