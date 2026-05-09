# Build Script for AI-Powered Career Guidance Platform

echo "🚀 Building AI-Powered Career Guidance Platform..."

# Check prerequisites
command -v docker >/dev/null 2>&1 || { echo "❌ Docker is required but not installed. Aborting." >&2; exit 1; }
command -v docker-compose >/dev/null 2>&1 || { echo "❌ Docker Compose is required but not installed. Aborting." >&2; exit 1; }

echo "✅ Prerequisites check passed"

# Build Docker images
echo "📦 Building Docker images..."

echo "  Building frontend..."
docker build -t career-guidance-frontend:latest ./frontend

echo "  Building backend..."
docker build -t career-guidance-backend:latest ./backend

echo "  Building ML service..."
docker build -t career-guidance-ml-service:latest ./ml-service

echo "✅ All images built successfully"

# Optional: Push to registry
if [ "$1" == "--push" ]; then
    echo "📤 Pushing images to registry..."

    if [ -z "$REGISTRY" ]; then
        echo "⚠️  REGISTRY environment variable not set. Using default: localhost:5000"
        REGISTRY="localhost:5000"
    fi

    docker tag career-guidance-frontend:latest $REGISTRY/career-guidance-frontend:latest
    docker tag career-guidance-backend:latest $REGISTRY/career-guidance-backend:latest
    docker tag career-guidance-ml-service:latest $REGISTRY/career-guidance-ml-service:latest

    docker push $REGISTRY/career-guidance-frontend:latest
    docker push $REGISTRY/career-guidance-backend:latest
    docker push $REGISTRY/career-guidance-ml-service:latest

    echo "✅ Images pushed to $REGISTRY"
fi

echo ""
echo "🎉 Build completed successfully!"
echo ""
echo "Next steps:"
echo "  • Run locally: docker-compose up"
echo "  • Deploy to K8s: kubectl apply -f k8s/"
echo "  • See QUICKSTART.md for more details"
