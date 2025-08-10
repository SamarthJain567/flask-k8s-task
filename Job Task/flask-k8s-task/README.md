# Apexo Labs Flask Kubernetes App

## Overview
A simple Python Flask application containerized with Docker and deployed to Kubernetes using Minikube.

## Steps to Run Locally

### 1. Clone the Repository
use command:
git clone <repo_url>
cd flask-k8s-task

### 2. Build Docker Image
use command:
docker build -t apexo-flask-app .

### 3. Start Minikube
use command:
minikube start
minikube image load apexo-flask-app:latest

### 4. Deploy to Kubernetes
use command:
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

### 5. Access the Application
use command:
minikube service apexo-flask-service

You will see the Flask app with the Apexo Labs logo.


