#!/bin/bash

set -e

echo "===================================="
echo "   DevOpsFlow Deployment Started"
echo "===================================="

echo "Step 1: Pulling latest API image from GHCR..."
docker compose pull api

echo "Step 2: Updating application containers..."
docker compose up -d

echo "Step 3: Checking running containers..."
docker compose ps

echo "===================================="
echo "   Deployment Completed Successfully"
echo "===================================="