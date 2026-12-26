# Kubernetes Microservices Deployment

Visitor counter with a web service, a counter API and Redis,
running on Minikube and deployed with Helm.

**Tech:** Kubernetes, Docker, Helm, Minikube

**Flow:** Browser -> web -> api -> redis

## Run
    minikube start
    docker build -t counter-api:v1 ./api
    docker build -t counter-web:v1 ./web
    minikube image load counter-api:v1
    minikube image load counter-web:v1
    minikube addons enable metrics-server
    helm install counter ./chart
    minikube service web

## What I tested
- Self-healing: deleted web pods and Kubernetes recreated them
- Autoscaling: under load, HPA scaled web from 2 to 6 pods
- Helm upgrade and rollback
