# High-Level Diagram (HLD)

## Goal : Build a minimal stateless login system that similates scaling from 1 to 1 million users

## Components Overview

### Frontend - : HTML/CSS
### Backend -:  Fastapi (stateless)
### Session Stored -: Redis to store session tokens
### Load Balancer -: NGINX reverse-proxy (round-robin to backend replicas)
### Databse -: Postgresql Primary + replica setup
### Orchestration -: Docker Compose for multi - container setup & simulated autoscaling

