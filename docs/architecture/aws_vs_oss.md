## AWS Architecture & Open-Source Alternatives

This document maps AJA Bench capabilities to AWS managed services and mature open-source alternatives that can be self-hosted while preserving security and usability.

### 1) Networking & Security
- **VPC & Subnets**: Amazon VPC → Kubernetes networking with Calico CNI
- **Internet & NAT**: IGW + NAT GW → MetalLB + External NAT (edge)
- **Private Networking**: AWS Transit Gateway → WireGuard / OpenVPN mesh
- **WAF / DDoS**: AWS WAF + Shield → ModSecurity (NGINX) + fail2ban

### 2) Authentication & RBAC
- **Identity Provider**: AWS Cognito → Keycloak
- **API Gateway Auth**: API Gateway Authorizers → Kong + OIDC Plugin
- **JWT**: Cognito User Pools → Keycloak + JWT libraries

### 3) Compute & Orchestration
- **Containers**: Amazon EKS → k0s/k3s (self-hosted)
- **Serverless**: AWS Lambda → OpenFaaS / Apache OpenWhisk
- **Registry**: Amazon ECR → Harbor

### 4) API & Microservices
- **Gateway**: Amazon API Gateway → Kong / KrakenD
- **Service Mesh**: AWS App Mesh → Istio / Linkerd
- **Messaging**: Amazon MQ / SQS → RabbitMQ / Apache Kafka

### 5) Data Storage
- **Relational**: Amazon Aurora (PostgreSQL) → PostgreSQL + Patroni + PgBouncer
- **NoSQL / Docs**: DocumentDB / DynamoDB → MongoDB / CouchDB
- **Search**: Amazon OpenSearch → OpenSearch / Elasticsearch
- **Caching**: ElastiCache (Redis) → Redis Cluster
- **Object Storage**: S3 → MinIO

### 6) CI/CD & IaC
- **CI/CD**: CodePipeline/CodeBuild → Jenkins / GitLab CI / Drone
- **GitOps**: CodeDeploy / CodePipeline → Argo CD / Flux CD
- **IaC**: CloudFormation / CDK → Terraform / Pulumi
- **Secrets**: AWS Secrets Manager → HashiCorp Vault

### 7) Observability
- **Metrics**: CloudWatch → Prometheus
- **Logs**: CloudWatch Logs → Loki / ELK
- **Tracing**: AWS X-Ray → Jaeger / Zipkin
- **Errors**: CloudWatch Alarms / Sentry → Grafana Alerts / Sentry (self-hosted)
- **Dashboards**: CloudWatch Dashboards → Grafana

### 8) Security & Compliance
- **Secrets Rotation**: Secrets Manager Rotation → Vault Auto-rotation
- **Vulnerability Scanning**: Amazon Inspector → Trivy / Clair
- **Image Scanning**: ECR Scan → Trivy / Anchore
- **Certificates**: ACM → cert-manager
- **CSPM**: Security Hub / GuardDuty → OpenSCAP / kube-bench

### 9) Deployment Workflow
- Code → Build & Test → Push Image → Deploy via Helm → GitOps sync via Argo CD
- Post-deploy smoke tests and monitoring/alerts integration

### Notes
- Choose managed AWS for speed of delivery; choose OSS for control/compliance
- Mix-and-match is common (e.g., EKS + Argo CD + Prometheus stack)


